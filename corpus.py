# /// script
# requires-python = ">=3.11"
# dependencies = ["httpx>=0.27"]
# ///
"""Build and maintain the local document corpus.

The committed record is data/sources.csv: one row per URL with how it was
found, when it was retrieved and a hash of what came back. Page contents go to
data/raw/, which git ignores, so the corpus can be rebuilt from the record
without redistributing the pages.

    uv run corpus.py discover cpf            # sitemaps and seeds into sources.csv
    uv run corpus.py fetch cpf --limit 20    # download pending rows, follow in-scope links
    uv run corpus.py fetch cpf --refresh     # re-download and report pages that changed
    uv run corpus.py register hdb URL FILE   # record a page saved by hand from a browser
    uv run corpus.py discover hdb --sitemap-file SITEMAP --robots-file ROBOTS   # both saved by hand

Scope per host is set in data/hosts.toml. httpx is the only dependency; it
brings its own certificate bundle, which the system Python on macOS may lack.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import re
import shutil
import sys
import time
import tomllib
import urllib.robotparser
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlsplit

import httpx

ROOT = Path(__file__).resolve().parent
SOURCES = ROOT / "data" / "sources.csv"
RAW = ROOT / "data" / "raw"
FIELDS = ["url", "agency", "discovery", "depth", "method", "status", "final_url",
          "content_type", "retrieved_at", "sha256", "file", "topic"]
MAX_CONSECUTIVE_FAILURES = 5


class Site:
    """One host's scope rules, robots.txt policy and request pacing."""

    def __init__(self, agency: str, config: dict, offline: bool = False,
                 robots_file: Path | None = None):
        if agency not in config:
            sys.exit(f"No [{agency}] section in data/hosts.toml")
        self.agency = agency
        self.cfg = config[agency]
        self.host = self.cfg["host"]
        self.user_agent = config["user_agent"]
        self.include = [re.compile(p) for p in self.cfg.get("include", [])]
        self.exclude = [re.compile(p) for p in self.cfg.get("exclude", [])]
        self.last_request = 0.0
        self.delay = 1.0
        self.client = httpx.Client(headers={"User-Agent": self.user_agent},
                                   follow_redirects=True, timeout=30)
        self.robots = urllib.robotparser.RobotFileParser()
        self.robots_loaded = False
        if robots_file:
            # A copy saved from a browser, for hosts that refuse scripted requests.
            self.robots.parse(robots_file.read_text(encoding="utf-8").splitlines())
            self.robots_loaded = True
        if offline:
            return
        status, _, _, body = self.get(f"https://{self.host}/robots.txt", check_robots=False)
        if status == 0:
            sys.exit(f"Could not read robots.txt for {self.host}; not proceeding without it.")
        if status in (401, 403):
            # Same convention the standard parser applies: a refused robots.txt
            # means the host does not want automated clients at all.
            self.robots.disallow_all = True
        elif status == 200:
            self.robots.parse(body.decode("utf-8", "replace").splitlines())
            self.robots_loaded = True
        else:
            self.robots.allow_all = True
        self.delay = max(config.get("delay_seconds", 3), self.robots.crawl_delay(self.user_agent) or 0)

    def blocked(self) -> bool:
        return not self.robots.can_fetch(self.user_agent, f"https://{self.host}/")

    def in_scope(self, url: str) -> bool:
        """The owner's robots.txt rules first, then this project's include and exclude."""
        parts = urlsplit(url)
        if parts.netloc != self.host:
            return False
        if self.robots_loaded and not self.robots.can_fetch(self.user_agent, url):
            return False
        if any(p.search(parts.path) for p in self.exclude):
            return False
        return any(p.search(parts.path) for p in self.include)

    def get(self, url: str, check_robots: bool = True) -> tuple[int, str, str, bytes]:
        """Return (status, final_url, content_type, body). Status 0 is a network error."""
        if check_robots and not self.robots.can_fetch(self.user_agent, url):
            return 999, url, "", b""
        for attempt in range(4):
            time.sleep(max(0.0, self.last_request + self.delay - time.monotonic()))
            self.last_request = time.monotonic()
            try:
                response = self.client.get(url)
            except httpx.HTTPError as err:
                print(f"  network error: {err}")
                return 0, url, "", b""
            if response.status_code in (429, 503) and attempt < 3:
                retry_after = response.headers.get("Retry-After", "")
                wait = int(retry_after) if retry_after.isdigit() else 30 * 2 ** attempt
                print(f"  throttled ({response.status_code}), waiting {wait}s")
                time.sleep(wait)
                continue
            content_type = response.headers.get("Content-Type", "").split(";")[0].strip()
            return response.status_code, str(response.url), content_type, response.content
        return 0, url, "", b""


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)


def normalise(url: str) -> str:
    """One spelling per page: no fragment, no query string, no trailing slash."""
    parts = urlsplit(urldefrag(url.strip())[0])
    return f"https://{parts.netloc}{parts.path.rstrip('/')}"


def load_rows() -> dict[str, dict]:
    if not SOURCES.exists():
        return {}
    with SOURCES.open(newline="", encoding="utf-8") as handle:
        return {row["url"]: row for row in csv.DictReader(handle)}


def save_rows(rows: dict[str, dict]) -> None:
    SOURCES.parent.mkdir(parents=True, exist_ok=True)
    temporary = SOURCES.with_suffix(".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(sorted(rows.values(), key=lambda r: (r["agency"], r["url"])))
    temporary.replace(SOURCES)


def add_row(rows: dict[str, dict], url: str, agency: str, discovery: str, depth: int) -> bool:
    if url in rows:
        return False
    rows[url] = dict.fromkeys(FIELDS, "") | {
        "url": url, "agency": agency, "discovery": discovery, "depth": str(depth)}
    return True


def sitemap_urls(site: Site, sitemap_url: str, seen: set[str]) -> list[str]:
    """Page URLs from a sitemap, following sitemap indexes."""
    if sitemap_url in seen:
        return []
    seen.add(sitemap_url)
    status, _, _, body = site.get(sitemap_url)
    if status != 200:
        print(f"  sitemap {sitemap_url}: status {status}")
        return []
    if sitemap_url.endswith(".gz"):
        body = gzip.decompress(body)
    try:
        root = ET.fromstring(body)
    except ET.ParseError:
        print(f"  sitemap {sitemap_url}: not XML (an error or maintenance page?)")
        return []
    found = [el.text.strip() for el in root.iter() if el.tag.endswith("}loc") and el.text]
    if not found:
        print(f"  sitemap {sitemap_url}: no URLs listed (an error or maintenance page?)")
    if root.tag.endswith("sitemapindex"):
        return [u for child in found for u in sitemap_urls(site, child, seen)]
    return found


def stop_if_blocked(site: Site) -> None:
    if site.blocked():
        sys.exit(f"{site.host} did not serve robots.txt to this client or disallows it. "
                 "Read its robots.txt in a browser. A sitemap saved by hand can be listed with "
                 f"`discover {site.agency} --sitemap-file FILE`; pages saved by hand are "
                 f"recorded with `register {site.agency} URL FILE`.")


def locations(xml_bytes: bytes) -> list[str]:
    root = ET.fromstring(xml_bytes)
    return [el.text.strip() for el in root.iter() if el.tag.endswith("}loc") and el.text]


def discover(site: Site, sitemap_file: Path | None = None) -> None:
    """Add in-scope URLs from sitemaps and seeds.

    A sitemap saved by hand from a browser serves hosts that publish one but
    refuse scripted requests; nothing is requested from the host in that case.
    """
    rows = load_rows()
    added, rejected = Counter(), Counter()
    if sitemap_file:
        found = locations(sitemap_file.read_bytes())
    else:
        stop_if_blocked(site)
        declared = site.robots.site_maps() or [f"https://{site.host}/sitemap.xml"]
        seen: set[str] = set()
        found = [u for sitemap in declared for u in sitemap_urls(site, sitemap, seen)]
    for url in map(normalise, found):
        if site.in_scope(url):
            added["xml_sitemap"] += add_row(rows, url, site.agency, "xml_sitemap", 0)
        else:
            rejected["/".join(urlsplit(url).path.split("/")[:3])] += 1
    for seed in site.cfg.get("seeds", []):
        added["seed"] += add_row(rows, normalise(f"https://{site.host}{seed}"), site.agency, "seed", 0)
    save_rows(rows)
    print(f"{site.agency}: added {dict(added) or 'nothing new'}")
    if rejected:
        print("Out of scope in the sitemaps, by path (widen `include` if any belong):")
        for prefix, count in rejected.most_common(15):
            print(f"  {count:5d}  {prefix}")


def store(site: Site, row: dict, body: bytes, content_type: str) -> str:
    """Write the raw bytes and return the content hash."""
    suffix = ".pdf" if "pdf" in content_type else ".html"
    slug = re.sub(r"[^a-z0-9]+", "-", urlsplit(row["url"]).path.lower()).strip("-")[-60:] or "index"
    name = f"{slug}-{hashlib.sha256(row['url'].encode()).hexdigest()[:8]}{suffix}"
    folder = RAW / site.agency
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_bytes(body)
    row["file"] = f"data/raw/{site.agency}/{name}"
    return hashlib.sha256(body).hexdigest()


def fetch(site: Site, limit: int, refresh: bool) -> None:
    stop_if_blocked(site)
    rows = load_rows()
    max_depth = site.cfg.get("max_depth", 2)
    wanted = lambda r: r["agency"] == site.agency and r["method"] != "saved-by-hand" and (refresh or not r["status"])
    done = failures = 0
    while done < limit:
        pending = [r for r in rows.values() if wanted(r) and r.get("_seen") is None]
        if not pending:
            break
        row = pending[0]
        row["_seen"] = True
        if row["url"].lower().endswith(".pdf") and not site.cfg.get("fetch_pdfs", False):
            row["status"], row["content_type"] = "skipped-pdf", "application/pdf"
            continue
        status, final_url, content_type, body = site.get(row["url"])
        done += 1
        row.update(status=str(status), final_url=final_url, content_type=content_type,
                   retrieved_at=date.today().isoformat(), method="fetched")
        print(f"  {status} {row['url']}")
        if status != 200:
            failures += 1
            if failures >= MAX_CONSECUTIVE_FAILURES:
                print("Stopping: repeated failures. Check the host before retrying.")
                break
            continue
        failures = 0
        if urlsplit(final_url).netloc != site.host:
            row["status"] = "redirected-offsite"
            continue
        digest = store(site, row, body, content_type)
        if refresh and row["sha256"] and row["sha256"] != digest:
            print(f"    CHANGED since {row['retrieved_at']}")
        row["sha256"] = digest
        if content_type == "text/html" and int(row["depth"] or 0) < max_depth:
            parser = LinkParser()
            parser.feed(body.decode("utf-8", "replace"))
            for href in parser.links:
                link = normalise(urljoin(final_url, href))
                if site.in_scope(link):
                    add_row(rows, link, site.agency, "internal_link", int(row["depth"] or 0) + 1)
        save_rows({u: {k: r[k] for k in FIELDS} for u, r in rows.items()})
    save_rows({u: {k: r[k] for k in FIELDS} for u, r in rows.items()})
    left = sum(1 for r in rows.values() if r["agency"] == site.agency and not r["status"])
    print(f"{site.agency}: fetched {done}, {left} still pending")


def register(agency: str, url: str, file: Path) -> None:
    """Record a page saved by hand, for hosts that refuse automated clients."""
    rows = load_rows()
    url = normalise(url)
    add_row(rows, url, agency, "manual", 0)
    body = file.read_bytes()
    folder = RAW / agency
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / file.name
    if file.resolve() != target.resolve():
        shutil.copyfile(file, target)
    rows[url].update(method="saved-by-hand", status="200", final_url=url,
                     content_type="application/pdf" if file.suffix == ".pdf" else "text/html",
                     retrieved_at=date.fromtimestamp(file.stat().st_mtime).isoformat(),
                     sha256=hashlib.sha256(body).hexdigest(), file=f"data/raw/{agency}/{file.name}")
    save_rows(rows)
    print(f"registered {url}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    discover_parser = commands.add_parser("discover")
    discover_parser.add_argument("agency")
    discover_parser.add_argument("--sitemap-file", type=Path,
                                 help="read a sitemap saved from a browser instead of requesting one")
    discover_parser.add_argument("--robots-file", type=Path,
                                 help="apply a robots.txt saved from a browser")
    fetch_parser = commands.add_parser("fetch")
    fetch_parser.add_argument("agency")
    fetch_parser.add_argument("--limit", type=int, default=25, help="requests this run")
    fetch_parser.add_argument("--refresh", action="store_true", help="re-download fetched pages")
    register_parser = commands.add_parser("register")
    register_parser.add_argument("agency")
    register_parser.add_argument("url")
    register_parser.add_argument("file", type=Path)
    args = parser.parse_args()

    if args.command == "register":
        register(args.agency, args.url, args.file)
        return
    config = tomllib.loads((ROOT / "data" / "hosts.toml").read_text(encoding="utf-8"))
    if args.command == "discover":
        site = Site(args.agency, config, offline=bool(args.sitemap_file), robots_file=args.robots_file)
        if args.sitemap_file and not args.robots_file:
            print("  no --robots-file given: the host's robots.txt rules are not applied")
        discover(site, args.sitemap_file)
    else:
        fetch(Site(args.agency, config), args.limit, args.refresh)


if __name__ == "__main__":
    main()
