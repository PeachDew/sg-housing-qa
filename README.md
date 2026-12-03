# sg-housing-qa

Question answering over Singapore's public housing rules, with cited sources and
measured accuracy.

A first-time buyer's questions cross four agencies: HDB sets eligibility and
grants, CPF Board sets how savings may be used, IRAS sets stamp duty, and MAS
sets loan limits. No single site answers "how much cash do I need upfront for
this flat?". This project retrieves the relevant passages from all four and
answers from them, or says the sources do not cover the question.

Not financial or legal advice. Rules change; every answer shows its source and
the date that source was retrieved.

## Status

Data collection. `corpus.py` builds the source record; nothing else exists yet.

## Scope

**In scope**

- Questions about buying a first home in Singapore whose answers are stated in
  official published guidance.
- Answers that cite the passages they rely on.
- An explicit "not covered by the sources" outcome.
- Measurement of every stage: retrieval, answer correctness, cost, latency.

**Question types the system must handle**

| Type | Example shape |
|---|---|
| Lookup | What is the condition, limit or amount for X? |
| Conditional | Given this household, does rule X apply? |
| Cross-agency | A question needing passages from two or more agencies. |
| Procedural | What are the steps and timeline for X? |
| Unanswerable | A question the sources do not answer. Correct behaviour is to refuse. |

**Out of scope**

- Personal advice or recommendations on what to buy.
- Calculators and arithmetic over the user's own figures.
- Resale prices and other transaction data.
- Private property, beyond the stamp duty and loan rules that also apply to it.
- Multi-turn conversation and memory.
- A user interface. The deliverable is a command-line tool and an evaluation report.

## Sources

| Agency | Site | Topics to collect |
|---|---|---|
| HDB | hdb.gov.sg | Eligibility schemes for new and resale flats, housing grants, income ceilings, the sales and application process, minimum occupation period, HDB housing loans, resale procedure |
| CPF Board | cpf.gov.sg | Using CPF savings for housing, withdrawal and valuation limits, accrued interest, Home Protection Scheme |
| IRAS | iras.gov.sg | Buyer's stamp duty, additional buyer's stamp duty, remissions |
| MAS | mas.gov.sg | Loan-to-value limits, mortgage servicing ratio, total debt servicing ratio |

Target size: 150 to 300 pages in total. Fewer makes retrieval too easy to be
worth measuring.

## Getting the data

Page contents are not committed. The repository holds the list of sources and
the code that fetches them, so the corpus can be rebuilt without redistributing
government content.

### 1. Check permission first

Read each site's terms of use and record, per agency, whether automated access
and local copies for personal research are permitted. Do this before fetching
anything. Access notes observed on 2026-12-04:

| Site | robots.txt | Note |
|---|---|---|
| cpf.gov.sg | Present. Disallows member and login paths only. | Sitemap at `/sitemap.xml`. |
| mas.gov.sg | Present. `Crawl-delay: 2`. | Sitemap at `/sitemap.xml`. |
| iras.gov.sg | None found (the path returns a not-found page). | Terms of use govern. |
| hdb.gov.sg | Read in a browser: allows `/` for all user agents, disallows about 120 transaction and e-service paths, and declares a sitemap at `/sitemap.xml`. | Scripted requests still receive HTTP 403 from the CDN, robots.txt included. See below. |

HDB's robots.txt permits crawling its informational pages, but its CDN turns
away scripted clients regardless, so `corpus.py` cannot fetch from it. Save its sitemap and robots.txt from a
browser into `data/raw/hdb/` and list the pages with
`discover hdb --sitemap-file ... --robots-file ...`, then save the chosen pages
by hand and `register` each one. Do not disguise the script as a browser to get
past the block.

### 2. Set the scope per host

`data/hosts.toml` holds, for each agency, the seed pages and the `include` and
`exclude` path patterns that define a content page. Edit these first. The
defaults cover CPF home ownership and IRAS stamp duty for property; MAS has no
seeds yet.

### 3. Discover, then fetch

```
uv run corpus.py discover cpf            # sitemaps and seeds into data/sources.csv
uv run corpus.py fetch cpf --limit 20    # download pending rows, follow in-scope links
uv run corpus.py fetch cpf --refresh     # re-download and report pages that changed
uv run corpus.py register hdb URL FILE   # record a page saved by hand from a browser
uv run corpus.py discover hdb --sitemap-file FILE --robots-file FILE   # both saved by hand
```

`discover` reads the sitemaps declared in robots.txt and prints the paths it
left out, so the scope can be widened deliberately. `fetch` follows links only
to pages that match the scope, up to `max_depth`. It obeys robots.txt, waits
between requests, backs off when throttled, and stops after repeated failures.
PDFs are listed but not downloaded unless `fetch_pdfs` is set.

Site behaviour observed on 2026-12-04: the CPF sitemap lists about 3,700 URLs;
IRAS has no sitemap, so its pages are found by following links from the seed;
the MAS sitemap returned a maintenance page.

### 4. The record

`data/sources.csv`, committed, one row per URL:

| Column | Meaning |
|---|---|
| `url` | Page address, without query string or fragment |
| `agency` | `hdb`, `cpf`, `iras` or `mas` |
| `discovery` | `xml_sitemap`, `seed`, `internal_link` or `manual` |
| `depth` | Links followed from a seed to reach it |
| `method` | `fetched` or `saved-by-hand` |
| `status` | HTTP status, `skipped-pdf` or `redirected-offsite`; empty while pending |
| `final_url` | Address after redirects |
| `content_type` | As reported by the server |
| `retrieved_at` | Date the copy was taken |
| `sha256` | Hash of the raw bytes |
| `file` | Path of the local copy |
| `topic` | Filled in by hand |

The hash covers raw bytes, which can differ between two fetches of an unchanged
page. Once text extraction exists, hash the extracted text to detect real
changes.

### 5. Local copies

```
data/
  hosts.toml           committed
  sources.csv          committed
  raw/<agency>/        original HTML or PDF, untouched, ignored by git
  text/<agency>/       extracted text, ignored by git
```

Keep the raw files unmodified. Extraction will be redone many times as
chunking changes, and each redo should start from the same bytes. Extraction
is not part of `corpus.py`.

### 6. Record what is missing

Note in the decisions log any topic with no usable page, and any page whose
content sits in tables, accordions, images or PDFs. These are the cases
retrieval will get wrong, and the test set should include them.

## Build order

1. Test set: 50 to 100 hand-written questions with reference answers and source passages, split into dev and held-out.
2. A single direct model call, with token and cost accounting.
3. Retrieval by hand: chunking, embeddings, keyword baseline, hybrid. Measured with recall@k and MRR.
4. Answers with citations and a refusal outcome.
5. Evaluation harness: deterministic checks, then an LLM judge validated against hand labels.
6. Concurrency, timeouts and retries, with latency measured before and after.
7. Tracing with tokens, cost and latency per stage.
8. Container, tests, and a CI job that fails when evaluation scores regress.

## Working rules

- The test set is written before the system it tests.
- Every change is measured before and after.
- A confident wrong answer is the worst outcome and is counted separately from a refusal.
- Decisions are logged below with the alternative rejected and the number that decided it.

## Decisions log

| Date | Decision | Alternative rejected | Evidence |
|---|---|---|---|
| | | | |
