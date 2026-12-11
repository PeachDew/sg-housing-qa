# Data options for the QA project

Result of the research in `docs/data-research-brief.md`, run unattended on
2026-12-11 (UTC, session clock). Every licence clause and dataset fact below
was read on that date unless a line says otherwise.

**End state: done.** Nine candidates screened, five passed the gates, three
shortlisted: vLLM documentation, Kubernetes documentation, Docker
documentation.

**Review page:** <https://claude.ai/artifact/Ms3eomDJZdfkBEdsa8SbJE>
(private to the owner until shared). It shows the screen and the scores below
as a sortable, filterable table; its source is `docs/data-options.html`. It
makes no claim this file lacks.

> **Reminder for the owner: restore the network setting.** The Default
> environment's network access was set to unrestricted for this research only.
> Set it back to **Limited**, with these allowed domains: `api.render.com`,
> `*.onrender.com`, `gitlab.aisingapore.net`,
> `techassessment.blob.core.windows.net`, and with package managers and MCP
> servers both still allowed.

## Setup checks

Run once at the start of the session, before the task was given. All three
passed.

| Check | Command | Result |
|---|---|---|
| Agent kit | `ls -la ~/.claude/CLAUDE.md; readlink -f ~/.claude/CLAUDE.md; head -n 1 ~/.claude/CLAUDE.md; ls -la ~/.claude/skills/` | `/root/.claude/CLAUDE.md -> /root/agent-kit/AGENTS.md`; first line `# Working agreement`; the checkout's remote is `https://github.com/PeachDew/agent-kit.git`; `~/.claude/skills` links `conventional-commits` and `refine-loop` (and ten other kit skills) into `/root/agent-kit/skills/`. |
| Repository | `git fetch origin` and `git push --dry-run origin HEAD:claude/keen-archimedes-42aoyj` | Fetch exit 0. Dry run printed `* [new branch] HEAD -> claude/keen-archimedes-42aoyj`, exit 0. A dry run confirms authentication, not that branch protection accepts a write. |
| Network | `curl -sS https://creativecommons.org/licenses/by/4.0/` then `grep -c "Attribution 4.0 International"`; the same URL with the web-fetch tool | curl: HTTP 200, 3 matching lines, title `Deed - Attribution 4.0 International - Creative Commons`. Web fetch: returned the same title and the heading "Attribution 4.0 International". |

## Choices the brief left open

Each is my choice, with the reason. The owner may overturn any of them.

1. **Screening order.** The stop rule (five passes or fifteen screened) makes
   the order decide which candidates are examined at all. I fixed the order
   before reading any licence: my prior guess at rank under the brief's
   criteria, alternating between the owner's three domains so the five passes
   could not all come from one. Every candidate I opened a licence or a
   dataset page for is counted as screened; none was examined off the record.
2. **Size gate and subsets.** Where a source exceeds 1,000,000 words, I
   applied gate 3 to a subset only if the subset is defined by path or by a
   field in the data and is a corpus someone would naturally choose (for
   example, the Kubernetes docs without the generated API reference). I
   treated random sampling to fit the range as lowering the gate, so a source
   with no such subset fails. This rule fails WixQA, which would otherwise
   have ranked first. See the note under the screen table.
3. **What counts as a small sample.** Gate 2 requires the obtaining command
   to be run and gate 3 requires a word count. For repositories I made a
   shallow, blob-filtered, sparse clone of the documentation directory only,
   in a scratch directory outside the repository, and counted words with
   `wc -w`. For datasets I downloaded files under 300 KB in full and at most
   the first 4 MB of anything larger. Nothing was copied into this
   repository.
4. **Word counts** are `wc -w` over Markdown source. They include front
   matter, code blocks and template markup, so they overstate prose by an
   amount I did not measure.
5. **Reading a licence against the four uses.** No licence read here names
   "automated retrieval" or "sending text to a model API". Following gate 1,
   such a use is recorded as *not addressed*. Where a general grant (the right
   to reproduce) plausibly covers it, I quote the grant and mark the reading
   as my inference. This is not legal advice.
6. **Costing the owner's minutes.** I used only the brief's two rates: 1 to 2
   minutes to review a drafted or computed item, 5 to 10 minutes to write one.
   A gold core of 20 items is costed as written from scratch. Familiarity with
   the domain is expressed as where in the range the owner is likely to land,
   not as a different rate. Which domains the owner knows is my inference from
   the brief (AI tooling and developer tooling known; security not).
7. **No committed code beyond the review page.** A throwaway script in the
   scratch directory fetched each licence URL again and checked the quotes.
   It is not in the repository.

One discrepancy to note: the brief says the owner settled its decisions on
2026-12-12, and the session clock read 2026-12-11 throughout. I used the
clock.

## 1. Screen

```mermaid
flowchart TD
  S["Screened: 9"]
  S --> F1["Failed gate 1, licence: 2<br/>GitLab handbook<br/>OpenAI API documentation"]
  S --> F3["Failed gate 3, size: 2<br/>WixQA<br/>MTRAG Cloud corpus"]
  S --> P["Passed all six gates: 5"]
  P --> SL["Shortlisted: 3<br/>vLLM docs<br/>Kubernetes docs<br/>Docker docs"]
  P --> NS["Passed, ranked 4 and 5<br/>Hugging Face Transformers docs<br/>OWASP application security set"]
```

In screening order:

| # | Candidate | Source | Result |
|---|---|---|---|
| 1 | vLLM documentation | `github.com/vllm-project/vllm`, `docs/` | **Passed** |
| 2 | Kubernetes documentation, without generated reference | `github.com/kubernetes/website`, `content/en/docs/` | **Passed** on a path-defined subset: 833,740 of 1,861,154 words |
| 3 | WixQA (Wix help centre and question sets) | `huggingface.co/datasets/Wix/WixQA` | **Failed gate 3.** About 2.3M words, estimated from the first 4 MB (473 articles, mean 368 words, times 6,221 articles). No field-defined subset fits: `article_type = article` alone is about 2.2M. |
| 4 | GitLab handbook | `gitlab.com/gitlab-com/content-sites/handbook` | **Failed gate 1.** GitLab's website terms forbid automated retrieval and reproduction of site content unless a content licence permits it, and the only licence in the repository speaks of "the GitLab Software". |
| 5 | OWASP application security set: ASVS 4.0 and 5.0, Cheat Sheet Series, Web Security Testing Guide | `github.com/OWASP/ASVS`, `/CheatSheetSeries`, `/wstg` | **Passed.** 674,538 words across the three. |
| 6 | Hugging Face Transformers documentation | `github.com/huggingface/transformers`, `docs/source/en/` | **Passed.** 646,972 words. |
| 7 | OpenAI API documentation | `developers.openai.com/api/docs` | **Failed gate 1.** OpenAI's Terms of Use forbid copying its services, which include its websites, and extracting data programmatically. |
| 8 | MTRAG Cloud corpus (IBM Cloud documentation with human-written conversations) | `github.com/IBM/mt-rag-benchmark` | **Failed gate 3.** 57,638 documents in an 18.8 MB compressed file. Not downloaded; at any plausible document length this is several times 1M words (my inference from the count). |
| 9 | Docker documentation | `github.com/docker/docs`, `content/` | **Passed.** 958,139 words. |

The fifth pass came at candidate 9, so screening stopped there.

**Evidence for the failures** (all read 2026-12-11):

- *GitLab handbook.* The terms at
  <https://handbook.gitlab.com/handbook/legal/policies/website-terms-of-use/>
  list as prohibited: "Using any process or device (automated or otherwise) to
  retrieve, index, “data mine”, “scrape”, or in any way reproduce the
  presentation of this website or its Content, unless otherwise permitted
  under applicable content licensing permissions." The repository's licence at
  <https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/f7a77dbdd45f8bf4061d65bc6bb24f8285aa3d11/LICENSE>
  grants MIT terms under the heading "With regard to the GitLab Software:",
  and the site footer at <https://handbook.gitlab.com/> reads "© 2026 GitLab
  All Rights Reserved". Whether handbook prose counts as "the GitLab Software"
  is unclear to me, and a prohibition with an unclear exception is not
  "clearly licensed". The handbook is otherwise the closest thing found to a
  customer's internal documents (4,760 Markdown files), so it is worth one
  email to GitLab if the owner wants it.
- *OpenAI API documentation.* The terms at
  <https://openai.com/policies/row-terms-of-use/> (effective 2026-01-01) say
  they "apply to your use of ChatGPT, DALL·E, and OpenAI’s other services for
  individuals, along with any associated software applications and websites
  (all together, “Services”)", and that you may not "Modify, copy, lease, sell
  or distribute any of our Services." or "Automatically or programmatically
  extract data or Output (defined below)." Scripted requests do succeed
  (HTTP 200 for `https://developers.openai.com/llms.txt` and
  `/api/docs`), and the site publishes Markdown versions of its pages, but
  I found no licence granting the right to store or republish them.
- *WixQA.* Licence and access are fine: the dataset card at
  <https://huggingface.co/datasets/Wix/WixQA/raw/d662dc42479c14e202eccd832f8c4b66a035c4cc/README.md>
  says "Released under the **MIT License**. Cite “Wix.com AI Research” when
  using the data." Only size fails.
- *MTRAG.* The document count is from the table in
  <https://raw.githubusercontent.com/IBM/mt-rag-benchmark/e0970de1b1207c2a9506adf238e6e1a22037e38a/README.md>;
  the file size is from `git ls-tree -l`.

**A note on WixQA, because the rule that fails it is mine.** It is the only
candidate found with human-sourced questions ready to use: 200 from real
support tickets with expert-written answers (52 cite two or three articles)
and 200 distilled from support chats (27 cite two or three), each with the
IDs of the articles that answer it. A 75-item test set drawn from them would
cost about 75 to 150 owner minutes (75 existing items reviewed at 1 to 2
minutes, none written), half the cost of any passing candidate.
It fails gate 3 as published and passes only if the corpus is sampled down.
It also sits outside the three domains the owner settled: a website builder's
help centre is neither tooling documentation nor a subject worth the owner's
learning time. Its corpus is a snapshot dated 2024-12-02 (dataset card). I
did not count it as a pass.

**Named but not screened** (the stop rule was reached first; no claim is made
about any of them): PyTorch documentation, GitLab product documentation,
LangChain documentation, Anthropic API documentation, Ray and KServe
documentation.

## 2. Entries

### Scores at a glance

Criteria in the brief's order. Rank follows the brief's rule: first
criterion, then ties broken by the rest in order.

| Rank | Candidate | 1. Vouch cheaply | 2. Retrieval needed | 3. Mirrors a customer | 4. Enjoyable | 5. Second project | Owner minutes, 75 items |
|---|---|---|---|---|---|---|---|
| 1 | vLLM docs | medium | high | medium | medium | high | 155 to 310 |
| 2 | Kubernetes docs | medium | medium | high | medium | high | 155 to 310 |
| 3 | Docker docs | medium | medium | high | medium | medium | 155 to 310 |
| 4 | Hugging Face Transformers docs | medium | medium | medium | medium | medium | 155 to 310 |
| 5 | OWASP set | low | medium | high | high | low | 155 to 310, upper half likely |

The minutes are identical because no passing candidate has a usable existing
question set, so each needs the same mix: 20 gold items written at 5 to 10
minutes (100 to 200) and 55 reviewed at 1 to 2 minutes (55 to 110). The first
criterion therefore separates candidates only by domain familiarity, and the
ranking is decided mostly by criteria 2, 3 and 5. That is a weak basis for
the top spot; see the shortlist.

### Licence texts used by more than one entry

Three entries use Apache-2.0 and two use Creative Commons licences. Each
entry quotes the clause from that candidate's own licence file. Hosting terms
are quoted once here.

- **GitHub Acceptable Use Policies**,
  <https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies>,
  section 7: "Scraping refers to extracting information from our Service via
  an automated process, such as a bot or webcrawler. Scraping does not refer
  to the collection of information through our API." and "You may use
  information from our Service for the following reasons, regardless of
  whether the information was scraped, collected through our API, or obtained
  otherwise:" (the list that follows names researchers, on condition that
  resulting publications are open access, and archivists). The policy does not
  mention `git clone`. My reading: cloning a public repository is the access
  the host provides, and is not what this section restricts.

### vLLM documentation

**Pitch.** Answer an operator's questions about configuring and running the
vLLM inference server from documentation that changes every week, citing the
page and section.

**Licence.** Apache-2.0. File:
<https://raw.githubusercontent.com/vllm-project/vllm/d37875e23614729a7059089bb6c7f48245ef25fc/LICENSE>,
read 2026-12-11. The licence covers documentation source. Its definition
reads:

> "Source" form shall mean the preferred form for making modifications,
> including but not limited to software source code, documentation source,
> and configuration files.

| Use | Clause | Reading |
|---|---|---|
| Automated retrieval | Not addressed by the licence. GitHub's policy is quoted above. | Not addressed; cloning is not forbidden by the host's terms. |
| Storing copies | "each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form." | Permitted ("reproduce"). |
| Sending text to a model or embedding API | Not addressed by name. The same grant, plus "You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:" | Not addressed; covered by the reproduce grant on my reading. |
| Publishing short excerpts | The same grant ("distribute the Work and such Derivative Works"), on conditions including "You must give any other recipients of the Work or Derivative Works a copy of this License; and" | Permitted with conditions: ship a copy of the licence with the test set, say what was changed, keep notices. |

**Obtaining it.**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/vllm-project/vllm
```

```bash
git -C vllm sparse-checkout set docs examples
```

Succeeded 2026-12-11. HEAD was `d37875e23614729a7059089bb6c7f48245ef25fc`
(committed 2026-12-11T16:29:06Z).

- **Size and format.** `docs/` holds 259 Markdown files, 329,406 words
  (MkDocs). Largest sections: `features/` 97,828 words in 68 files, `design/`
  62,178, `models/` 29,407, `training/` 27,564, `serving/` 25,812.
  `examples/` holds a further 102,720 words in 178 `.py` and `.md` files,
  not counted above.
- **Pinning.** Release tags. The latest is `v0.35.0`, commit
  `4cc0dd4cb95e7cbe783e2532778520cfda95b914`, dated 2026-12-07. A commit hash
  also works.
- **Sample inspected.** `configuration/optimization.md`,
  `features/sleep_mode.md`, `features/tool_calling.md`, `features/lora.md`,
  `usage/security.md`, `serving/expert_parallel_deployment.md`.

**Cleaning and what it teaches.** Moderate.

- 344 snippet includes (`--8<--`) pull text into pages at build time. Most
  point outside `docs/`, at Python source such as `vllm/entrypoints` (58) and
  `vllm/model_executor` (37). Unresolved, those passages are missing from the
  corpus. Resolving them teaches the difference between indexing source and
  indexing what a reader sees.
- The API reference and the command-line argument pages are generated at
  build time: `docs/api/` holds 168 words and `docs/cli/` 1,441. Questions
  about a flag's default often have no answer in the Markdown.
- 602 admonitions, 79 tab blocks, and 101 files with pipe tables, including
  8,875 words of support tables in `models/supported_models.md`. These teach
  table-aware chunking.

**Example questions.**

1. *Single document.* On a CUDA GPU with default settings, what does
   `gpu_memory_utilization` default to, and what is the default where vLLM
   falls back to estimate-based sizing? Answer: 1.0, and 0.92.
   `docs/configuration/optimization.md`, "GPU Memory Utilization".
2. *Several documents.* What does the Expert Parallel Load Balancer do, and
   can it be used while serving LoRA adapters? Answer: it redistributes expert
   mappings across expert-parallel ranks to even out load
   (`docs/serving/expert_parallel_deployment.md`); no, "LoRA is not supported
   with EPLB because LoRA adapter weights are not migrated with the experts"
   (`docs/features/lora.md`).
3. *Unanswerable.* What does level 3 sleep discard? The docs define levels 1
   and 2 (`docs/features/sleep_mode.md`); the phrase "level 3" appears in no
   file under `docs/`.

**Routes and the owner's minutes.**

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 0 | A Hugging Face Hub search for "vllm" listed no documentation question set. |
| Mined real questions | 0 | Stack Overflow has 30 questions tagged `vllm`, one with an accepted answer (Stack Exchange API). GitHub issues and the project forum were not examined; their terms were not read. |
| Generated from structure | 15 | The support tables in `models/supported_models.md` parse into rows. |
| Drafted by a model, checked by the owner | 30 | 15 single-page, 15 from page pairs. |
| Gold core, written by the owner | 20 | |
| Unanswerable by construction | 10 | |

20 written at 5 to 10 minutes plus 55 reviewed at 1 to 2 minutes: **155 to
310 minutes**. The owner's second project uses vLLM, so the lower half is
likely.

**Why an enterprise AI team would recognise it.** A platform team that runs
model serving for other teams fields exactly these questions: which flag,
what default, what changed. The documentation moved between the `v0.35.0` tag
(2026-12-07) and the HEAD I cloned four days later, so an answer without a
version and a citation cannot be trusted.

**Main risk.** It is one publisher's repository. "Several sources" has to be
built from its parts (guides, design notes, examples, generated reference),
and the pinned version ages fast, so test items need re-checking at each
version bump.

**Scores.**

1. *Vouch cheaply:* medium. 155 to 310 minutes, known domain, but no existing
   or mined questions.
2. *Retrieval needed:* high. The latest release tag is four days old and
   HEAD has already moved past it. The default in example 1 differs from the
   0.9 I recall from older releases (my recollection, not checked this run).
3. *Mirrors a customer:* medium. Fast version churn and citations matter, but
   one source.
4. *Enjoyable:* medium. A wrong flag has a visible cost (an out-of-memory
   crash or a rejected request), but the problem needs a specialist audience.
5. *Second project:* high. vLLM is named in it.

### Kubernetes documentation

**Pitch.** Answer a cluster operator's questions for a stated Kubernetes
version, where the right answer depends on the release in which a feature
became alpha, beta or stable.

**Licence.** CC BY 4.0. File:
<https://raw.githubusercontent.com/kubernetes/website/8a1d8004bb13cdff2193739d6fe8fb1eab850c71/LICENSE>,
read 2026-12-11. The site footer at <https://kubernetes.io/docs/home/> also
says "Documentation Distributed under CC BY 4.0".

| Use | Clause | Reading |
|---|---|---|
| Automated retrieval | Not addressed by the licence. GitHub's policy is quoted above. | Not addressed; cloning is not forbidden by the host's terms. |
| Storing copies | The licence grants the right to "reproduce and Share the Licensed Material, in whole or in part; and" | Permitted. |
| Sending text to a model or embedding API | Not addressed by name. "The Licensor authorizes You to exercise the Licensed Rights in all media and formats whether now known or hereafter created, and to make technical modifications necessary to do so." | Not addressed; a reproduction on my reading. The licence defines Share as "to provide material to the public by any means or process that requires permission under the Licensed Rights", which a request to an API is not, so the attribution condition does not attach. |
| Publishing short excerpts | "reproduce and Share the Licensed Material, in whole or in part; and" together with "produce, reproduce, and Share Adapted Material." The condition: "If You Share the Licensed Material (including in modified form), You must:" (retain creator identification, a copyright notice, a notice referring to the licence, and indicate changes). | Permitted with attribution. |

**Obtaining it.**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/kubernetes/website
```

```bash
git -C website sparse-checkout set content/en/docs
```

Succeeded 2026-12-11. HEAD was `8a1d8004bb13cdff2193739d6fe8fb1eab850c71`
(committed 2026-12-11T11:13:50Z). `hugo.toml` on that commit sets
`latest = "v1.37"`.

- **Size and format.** `content/en/docs/` holds 1,729 Markdown files,
  1,861,154 words (Hugo). The candidate is the subset that excludes
  `reference/kubernetes-api/` (714,075 words), `reference/kubectl/`
  (157,320), `reference/setup-tools/` (54,771), `reference/config-api/`
  (55,954), `contribute/` (44,471), `doc-contributor-tools/` and `home/`:
  **1,224 files, 833,740 words**. It keeps `concepts/` (297,122), `tasks/`
  (221,184), `tutorials/`, `setup/`, and the hand-written parts of
  `reference/`, including 491 feature-gate files.
- **Pinning.** A release branch plus a commit hash. Branches `release-1.34`,
  `release-1.35` and `release-1.36` exist; `main` documents v1.37. The
  repository has no release tags later than `v1.7-rc`.
- **Sample inspected.**
  `tasks/configure-pod-container/resize-container-resources.md`,
  `concepts/workloads/pods/pod-qos.md`, two feature-gate files, `hugo.toml`.

**Cleaning and what it teaches.** Substantial, and the most instructive of
the five.

- Hugo shortcodes carry meaning. In `concepts/`, `tasks/`, `tutorials/` and
  `setup/`: 879 glossary tooltips, 609 notes, 357 `feature-state` markers,
  335 `code_sample` references to YAML files stored outside
  `content/en/docs/`, 219 `skew` version calculations, 147 includes.
- Each feature-gate file is structured data with one line of prose. Its front
  matter lists stages with `fromVersion` and `toVersion`; the site renders
  these into tables. Joining that data to the prose pages teaches retrieval
  over mixed structured and unstructured sources.
- Adding a second version means a second branch of similar size, which would
  exceed the size gate. Keeping only pages that differ between branches
  teaches version-aware de-duplication.

**Example questions.**

1. *Single document.* If a Pod's `restartPolicy` is `Never`, what must each
   container's resize policy be? Answer: `NotRequired` for all resources.
   `tasks/configure-pod-container/resize-container-resources.md`.
2. *Several documents.* From which Kubernetes version is in-place Pod resize
   stable, and what happens to a resize that would change the Pod's QoS
   class? Answer: stable from 1.35
   (`reference/command-line-tools-reference/feature-gates/InPlacePodVerticalScaling.md`,
   which also gives alpha from 1.27 and beta from 1.33); "the resize is
   rejected by admission" (`concepts/workloads/pods/pod-qos.md`).
3. *Unanswerable.* In which version was the `InPlacePodVerticalScaling`
   feature gate removed? Its file lists a stable stage from 1.35 with no end
   version, and no line mentioning the gate under `content/en/docs/` mentions
   removal.

**Routes and the owner's minutes.**

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 0 | A Hub search listed third-party Kubernetes sets, for example `mcipriano/stackoverflow-kubernetes-questions` (tagged CC BY-SA 4.0). None was inspected, so none is counted. |
| Mined real questions | 15 | Stack Overflow has 23,578 questions tagged `kubernetes` with an accepted answer (Stack Exchange API). Licence: "Content contributed on or after 2018-05-02 (UTC) is distributed under the terms of" CC BY-SA 4.0 (<https://stackoverflow.com/help/licensing>). Most are old: of the 485 whose question body cites `kubernetes.io/docs`, one was created since 2025-01-01. Each needs checking against the pinned docs. The API's terms of use were not read; read them before mining. |
| Generated from structure | 15 | 491 feature-gate files give stage and version by code. |
| Drafted by a model, checked by the owner | 15 | Mostly page pairs. |
| Gold core, written by the owner | 20 | |
| Unanswerable by construction | 10 | |

**155 to 310 minutes.** The second project uses Kubernetes, so the lower half
is likely.

**Why an enterprise AI team would recognise it.** The site documents the
current release and the previous four at once, the same feature is described
in concept, task and reference pages, and what is true depends on the
cluster's version. That is the shape of most internal platform
documentation.

**Main risk.** Core Kubernetes is heavily represented in models' training
data, so a model with no retrieval will answer concept questions well. The
measurable gain sits in version-specific items, and the test set must be
weighted toward them or the project shows little.

**Scores.**

1. *Vouch cheaply:* medium. 155 to 310 minutes, known domain, and two cheap
   routes (structure, mined questions) that still need checking.
2. *Retrieval needed:* medium. Concepts are old and well known; release
   details are recent (`main` documents v1.37; in-place resize became stable
   in 1.35).
3. *Mirrors a customer:* high. Parallel versions, overlapping page types,
   structured and prose sources.
4. *Enjoyable:* medium. A wrong answer breaks a cluster upgrade, but the
   audience is specialist.
5. *Second project:* high. Kubernetes is named in it.

### Docker documentation

**Pitch.** Answer a developer's questions across Docker's product manuals
(Engine, Desktop, Build, Compose, Hub, AI tooling), where products overlap,
answers differ by product, and each product keeps its own release notes.

**Licence.** Apache-2.0. File:
<https://raw.githubusercontent.com/docker/docs/764450fe7b04854bbeb9d3e154cb0b3045e67c6a/LICENSE>,
read 2026-12-11. The repository's README states: "Copyright 2013-2026 Docker,
Inc., released under the [Apache 2.0
license](https://github.com/docker/docs/blob/main/LICENSE)."

| Use | Clause | Reading |
|---|---|---|
| Automated retrieval | Not addressed by the licence. GitHub's policy is quoted above. | Not addressed; cloning is not forbidden by the host's terms. |
| Storing copies | "each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form." | Permitted. |
| Sending text to a model or embedding API | Not addressed by name. The same grant, plus "You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:" | Not addressed; covered by the reproduce grant on my reading. |
| Publishing short excerpts | The same grant, on conditions including "You must give any other recipients of the Work or Derivative Works a copy of this License; and" | Permitted with conditions. |

**Obtaining it.**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/docker/docs
```

```bash
git -C docs sparse-checkout set --no-cone '/content/**/*.md'
```

Succeeded 2026-12-11. HEAD was `764450fe7b04854bbeb9d3e154cb0b3045e67c6a`
(committed 2026-12-11T16:27:29Z).

- **Size and format.** `content/` holds 1,012 Markdown files, 958,139 words
  (Hugo). `manuals/` is 915,915 of them: `engine/` 242,251, `desktop/`
  182,573, `ai/` 153,146, `build/` 83,567, `dhi/` 53,673, `docker-hub/`
  34,298, `compose/` 32,774. This is at the top of the size range.
- **Pinning.** A commit hash. The repository has tags (33 tag refs), which I
  did not inspect.
- **Sample inspected.** `manuals/ai/model-runner/_index.md` and
  `api-reference.md`, the directory listing of `manuals/`.

**Cleaning and what it teaches.** Moderate.

- Tabs carry conditions. In `manuals/ai/model-runner/api-reference.md` the
  base URL for containers is `http://model-runner.docker.internal` under the
  "Docker Desktop" tab and `http://172.17.0.1:12434` under "Docker Engine". A
  chunk that drops the tab name states a wrong answer. There are 420 tab
  shortcodes.
- 281 `release-date` shortcodes and 183 `summary-bar` shortcodes take values
  from data files outside `content/`.
- Ten release-notes pages or directories, one per product, are long pages of
  dated entries. They teach chunking by entry and answering "since when".

**Example questions.**

1. *Single document.* With Docker Engine rather than Docker Desktop, at what
   base URL do containers reach Docker Model Runner? Answer:
   `http://172.17.0.1:12434`. `manuals/ai/model-runner/api-reference.md`.
2. *Several documents.* Which inference engine does Docker Model Runner use by
   default, what does its vLLM engine require, and at what address do host
   processes reach the API over TCP? Answer: llama.cpp; NVIDIA GPUs, on Linux
   x86_64 or Windows with WSL2 (`manuals/ai/model-runner/_index.md`);
   `http://localhost:12434` (`api-reference.md`).
3. *Unanswerable.* Which FreeBSD release does Docker Model Runner support?
   "FreeBSD" appears in no file under `manuals/ai/`.

**Routes and the owner's minutes.**

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 0 | Not searched. |
| Mined real questions | 0 | Stack Overflow's `docker` tag was not queried, so none is counted. The licence quoted under Kubernetes would apply. |
| Generated from structure | 10 | Release dates in the release-notes pages. |
| Drafted by a model, checked by the owner | 35 | Including pairs across products. |
| Gold core, written by the owner | 20 | |
| Unanswerable by construction | 10 | |

**155 to 310 minutes.**

**Why an enterprise AI team would recognise it.** It is a vendor's whole
product documentation: several products, overlapping pages, answers that
depend on product and edition, and release notes that supersede older
statements. A support desk has this problem.

**Main risk.** Much of `engine/` and `compose/` is long-established material
that models already know, so the retrieval gain depends on the newer sections
(`ai/`, `dhi/`). I did not date those sections: a shallow clone has no
history.

**Scores.**

1. *Vouch cheaply:* medium. 155 to 310 minutes, familiar domain, no mined or
   existing questions counted.
2. *Retrieval needed:* medium. A mix of well-known and recent material; the
   recent share is not measured.
3. *Mirrors a customer:* high. Many products, per-product release notes,
   condition-dependent answers.
4. *Enjoyable:* medium. Easy to explain ("a help desk for Docker"); the cost
   of a wrong answer is mild.
5. *Second project:* medium. Containers underlie it, and the Model Runner
   pages mention vLLM, but Docker is not named in it.

### Hugging Face Transformers documentation

**Pitch.** Answer a practitioner's questions about loading, quantising,
fine-tuning and serving models with Transformers v5 from its guides and model
pages.

**Licence.** Apache-2.0. File:
<https://raw.githubusercontent.com/huggingface/transformers/228fb4590c2bb124b01671631881fe1e2b120884/LICENSE>,
read 2026-12-11. The documentation file I opened (`quicktour.md`) also starts
with an Apache-2.0 notice.

| Use | Clause | Reading |
|---|---|---|
| Automated retrieval | Not addressed by the licence. GitHub's policy is quoted above. | Not addressed; cloning is not forbidden by the host's terms. |
| Storing copies | "each Contributor hereby grants to You a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright license to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works in Source or Object form." | Permitted. |
| Sending text to a model or embedding API | Not addressed by name. The same grant, plus "You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:" | Not addressed; covered by the reproduce grant on my reading. |
| Publishing short excerpts | The same grant, on conditions including "You must give any other recipients of the Work or Derivative Works a copy of this License; and" | Permitted with conditions. |

**Obtaining it.**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/huggingface/transformers
```

```bash
git -C transformers sparse-checkout set --no-cone '/docs/source/en/**'
```

Succeeded 2026-12-11. HEAD was `228fb4590c2bb124b01671631881fe1e2b120884`
(committed 2026-12-11T16:40:33+01:00).

- **Size and format.** `docs/source/en/` holds 816 Markdown files, 646,972
  words. `model_doc/` is 384,031 words in 586 files; the 101 top-level guides
  are 151,026; `tasks/` 52,491; `quantization/` 25,501. Each file opens with
  a licence comment of about 100 words, so roughly 80,000 words of the total
  are repeated notices (estimate from one file).
- **Pinning.** Release tags: `v5.27.1` (commit `7c10499`, 2026-12-11);
  `v5.0.0` is dated 2026-01-26.
- **Sample inspected.** `quicktour.md`, `peft.md`,
  `quantization/bitsandbytes.md`, `serve-cli/serving.md`.

**Cleaning and what it teaches.** Moderate.

- 3,842 `[[autodoc]]` directives stand in for API reference text that lives
  in Python docstrings, so it is absent from the Markdown.
- 326 `<hfoptions>` blocks and 101 `<Tip>` blocks use the doc-builder's own
  syntax.
- 586 model pages share one template. Near-duplicate pages are a good test of
  whether retrieval picks the right one.

**Example questions.**

1. *Single document.* What is the default address of the server started by
   `transformers serve`? Answer: `http://localhost:8000`.
   `serve-cli/serving.md`.
2. *Several documents.* When fine-tuning QLoRA under FSDP, what does
   `Trainer` adjust, and which bitsandbytes feature saves a further 0.4 bits
   per parameter? Answer: the mixed precision policy, to match the
   quantization storage dtype (`peft.md`); nested quantization
   (`quantization/bitsandbytes.md`).
3. *Unanswerable.* Which port does `transformers serve` use for gRPC? "grpc"
   appears in no file under `docs/source/en/`.

**Routes and the owner's minutes.**

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 0 | `m-ric/huggingface_doc_qa_eval` has 65 model-generated items, tagged Apache-2.0, created 2024-01-08. The two rows I read cite the `tokenizers` and `diffusers` repositories, and the set predates v5, so I count none. |
| Mined real questions | 5 | Stack Overflow has 1,092 questions tagged `huggingface-transformers` with an accepted answer; 19 cite `huggingface.co/docs` in the question, one since 2025-01-01. |
| Generated from structure | 0 | No structured source was verified in the sample. |
| Drafted by a model, checked by the owner | 40 | |
| Gold core, written by the owner | 20 | |
| Unanswerable by construction | 10 | |

**155 to 310 minutes.**

**Why an enterprise AI team would recognise it.** A team supporting data
scientists answers "how do I do X with this library, in the version we run",
and a major version change (v5.0.0 in January 2026) makes older answers
wrong.

**Main risk.** The natural question "what does this parameter default to?"
is answered in docstrings, which the Markdown lacks. Without building the
site or parsing the Python source, many good questions are unanswerable for
the wrong reason.

**Scores.**

1. *Vouch cheaply:* medium. 155 to 310 minutes, known domain.
2. *Retrieval needed:* medium. A famous library, but the v5 line is from
   2026.
3. *Mirrors a customer:* medium. One source; near-duplicate pages and version
   change are realistic.
4. *Enjoyable:* medium.
5. *Second project:* medium. Fine-tuning is in scope there, but the brief
   names PyTorch, not Transformers.

### OWASP application security set

**Pitch.** Answer "what does the security standard require, how do I meet
it, and how do I test it?" across OWASP's verification standard, its
implementation cheat sheets and its testing guide, citing the requirement
number.

**Licence.** CC BY-SA 4.0 in all three repositories, read 2026-12-11:

- <https://raw.githubusercontent.com/OWASP/ASVS/55c2dab2cbfc9b80c8e838c114febf3b9dea733d/LICENSE.md>
- <https://raw.githubusercontent.com/OWASP/CheatSheetSeries/fd05f032bd1a200e0346c189caa67477e47f42b0/LICENSE.md>
- <https://raw.githubusercontent.com/OWASP/wstg/7e862098526c5196e6d06465408b1bc54f986a67/LICENSE>

Every clause below appears in all three files. The ShareAlike sentence is
quoted from the ASVS and WSTG files; the Cheat Sheet Series file has the same
sentence with a typographic apostrophe.

| Use | Clause | Reading |
|---|---|---|
| Automated retrieval | Not addressed by the licence. GitHub's policy is quoted above. | Not addressed; cloning is not forbidden by the host's terms. |
| Storing copies | "reproduce and Share the Licensed Material, in whole or in part; and" | Permitted. |
| Sending text to a model or embedding API | Not addressed by name. "The Licensor authorizes You to exercise the Licensed Rights in all media and formats whether now known or hereafter created, and to make technical modifications necessary to do so." | Not addressed; a reproduction on my reading, not Sharing, which the licence defines as "to provide material to the public by any means or process that requires permission under the Licensed Rights". |
| Publishing short excerpts | "produce, reproduce, and Share Adapted Material." Conditions: "If You Share the Licensed Material (including in modified form), You must:" (attribution), and "The Adapter's License You apply must be a Creative Commons license with the same License Elements, this version or later, or a BY-SA Compatible License." | Permitted with attribution, and a published test set that adapts the text must itself be licensed CC BY-SA 4.0 (my reading of when a question and answer pair is Adapted Material). |

**Obtaining it.** One command per repository, of this form:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/OWASP/ASVS
```

All three succeeded 2026-12-11. HEADs: ASVS `55c2dab` (2026-12-08),
CheatSheetSeries `fd05f03` (2026-12-11), wstg `7e86209` (2026-12-10).

- **Size and format.** Markdown. Cheat sheets: 144 files, 352,018 words. Web
  Security Testing Guide, `document/`: 184 files, 258,109 words. ASVS 5.0
  English: 27 files, 38,260 words; ASVS 4.0 English: 26,151 words. Total
  674,538. ASVS 5.0 is also published as CSV, JSON and XML in
  `5.0/docs_en/`; the CSV has 346 lines including its header.
- **Pinning.** ASVS tag `v5.0.0_release` (commit `5cf9b03`, 2025-05-30) and
  `v4.0.3_release`. WSTG tag `v4.2` (2020-12-03) or a commit hash. The Cheat
  Sheet Series has no tags; pin a commit hash.
- **Sample inspected.** ASVS `5.0/en/0x15-V6-Authentication.md`,
  `4.0/en/0x11-V2-Authentication.md` and Appendix C; the Authentication and
  Password Storage cheat sheets; `IndexASVS.md`.

**Cleaning and what it teaches.** Light. The Markdown is clean and
requirements sit in tables. The instructive part is versions: ASVS 4.0
requirement 2.1.1 became 6.2.1 in 5.0 with different content, so both the
numbering and the answer changed. `IndexASVS.md` in the cheat sheets (1,796
words) maps ASVS sections to cheat sheets, and 109 lines of the testing guide
reference the cheat sheets.

**Example questions.**

1. *Single document.* What minimum Argon2id configuration does the Password
   Storage Cheat Sheet recommend? Answer: 19 MiB of memory, an iteration
   count of 2, and 1 degree of parallelism.
   `cheatsheets/Password_Storage_Cheat_Sheet.md`.
2. *Several documents, with a version rule.* What minimum password length
   does ASVS require, and what does the Authentication Cheat Sheet say about
   shorter passwords when MFA is off? Answer: at least 8 characters, with 15
   strongly recommended (ASVS 5.0.0 requirement 6.2.1; ASVS 4.0 requirement
   2.1.1 said 12, and the later version governs); passwords shorter than 15
   characters are considered weak if MFA is not enabled
   (`cheatsheets/Authentication_Cheat_Sheet.md`).
3. *Unanswerable.* What does ASVS 5.0 require at Level 4? The files under
   `5.0/en/` name Level 1, Level 2 and Level 3; "Level 4" appears in none.

**Routes and the owner's minutes.**

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 0 | A Hub search listed `LANA-CyberSecurity/owasp-*` sets tagged "license:other". Not inspected. |
| Mined real questions | 0 | Not examined. |
| Generated from structure | 20 | The ASVS CSV gives requirement, chapter and level by code. |
| Drafted by a model, checked by the owner | 25 | |
| Gold core, written by the owner | 20 | |
| Unanswerable by construction | 10 | |

**155 to 310 minutes**, with the upper half likely: the brief places security
outside the domains the owner knows.

**Why an enterprise AI team would recognise it.** Compliance questions
against a versioned standard, with an auditor asking which clause supports
the answer, are a staple enterprise use of question answering.

**Main risk.** The ShareAlike condition reaches the published test set. The
cheat sheets are also widely read and probably well represented in training
data, and the testing guide's last tagged release is from 2020.

**Scores.**

1. *Vouch cheaply:* low. Unfamiliar domain, so both writing and reviewing
   land at the top of their ranges.
2. *Retrieval needed:* medium. ASVS 5.0 (May 2025) renumbered and changed
   requirements; the rest is older.
3. *Mirrors a customer:* high. Three sources that reference each other, and
   two versions of the standard.
4. *Enjoyable:* high. One sentence explains it, and a wrong answer is a
   security hole.
5. *Second project:* low.

## 3. Shortlist

By the brief's rule the top three are vLLM, Kubernetes and Docker. All five
passing candidates cost the same owner minutes, so the first criterion ranks
them only by familiarity, and the order among the top four comes from
criteria 2, 3 and 5. If I had to start tomorrow I would take vLLM.

### 1. vLLM documentation

It ranks first because it is the only candidate where retrieval is clearly
needed: the documentation changes between a release tag and four days later,
and at least one default in it differs from what older releases documented.
It is also the corpus the owner will read anyway for the second project, so
the 20 gold items teach something twice. Its weakness is that it is one
repository. The multi-document questions come from its internal seams:
feature pages against deployment pages, guides against design notes, and
prose against text that the build pulls in from Python source. The plan rests
on two assumptions the owner should check first: that questions about flags
can be answered without the generated reference pages, and that 329,406 words
in 259 files is large enough for retrieval to be hard. If either fails, add
`examples/` (102,720 words) or build the site and index its output.

```mermaid
flowchart LR
  subgraph docs["docs/ (259 files)"]
    opt["configuration/optimization.md"]
    tc["design/torch_compile.md"]
    lora["features/lora.md"]
    ep["serving/expert_parallel_deployment.md"]
    sleep["features/sleep_mode.md"]
    sec["usage/security.md"]
    sm["models/supported_models.md<br/>support tables"]
  end
  src["vllm/ Python source<br/>outside docs/"]
  gen["API and CLI reference<br/>generated at build"]
  opt -- "links to" --> tc
  lora -- "EPLB limitation" --- ep
  sleep -- "same endpoints,<br/>dev mode only" --- sec
  docs -- "344 snippet includes" --> src
  src --> gen
```

Solid arrows are links or includes I saw in the files; plain lines join pages
that state different facts about the same thing, which is where two-document
questions come from.

### 2. Kubernetes documentation

It ranks second because it mirrors a customer's problem best: several
supported versions documented at once, the same feature described on concept,
task and reference pages, and structured data (491 feature-gate files) beside
prose. It also has the two cheapest routes of any passing candidate, computed
answers from the feature-gate data and real questions from Stack Overflow,
though both still pass through the owner's review. It loses to vLLM on the
second criterion: models know core Kubernetes well, so the project must lean
on version-specific questions to show a gain. The plan assumes the owner
accepts the path-defined subset (833,740 words) and one version. A second
version would roughly double the corpus and break the size gate unless only
changed pages are kept.

```mermaid
flowchart LR
  task["tasks/.../resize-container-resources.md<br/>how to resize, resizePolicy"]
  fg["reference/.../feature-gates/<br/>InPlacePodVerticalScaling.md<br/>alpha 1.27, beta 1.33, stable 1.35"]
  qos["concepts/workloads/pods/pod-qos.md<br/>resize changing QoS is rejected"]
  life["concepts/workloads/pods/pod-lifecycle<br/>#pod-resize"]
  br["release-1.36, release-1.35, ...<br/>the same pages at older versions"]
  task -- "feature-state shortcode" --> fg
  qos -- "links to" --> life
  task --- qos
  fg -. "version decides which stage applies" .- br
```

### 3. Docker documentation

It ranks third, level with Kubernetes on customer likeness and behind it only
on the link to the second project. It is the closest of the five to a
vendor's support desk: 17 manual sections, answers that depend on which
product and edition the user has (the tab example in its entry), and release
notes per product that supersede older statements. Two cautions. At 958,139
words it sits at the top of the size range. And I could not date its
sections, so "retrieval is needed" is scored medium on the assumption that
the AI and hardened-image sections are recent; a no-retrieval baseline on 20
questions would settle that in an afternoon.

```mermaid
flowchart LR
  idx["ai/model-runner/_index.md<br/>engines: llama.cpp default, vLLM, Diffusers"]
  api["ai/model-runner/api-reference.md<br/>base URLs, by tab:<br/>Docker Desktop / Docker Engine"]
  eng["ai/model-runner/inference-engines.md"]
  rn["release notes, one per product<br/>desktop, engine, compose, build, ..."]
  data["data files outside content/<br/>release dates, feature availability"]
  idx -- "links to" --> eng
  idx --- api
  rn -- "release-date shortcode" --> data
  api -. "answer depends on product" .- rn
```

### Two caveats before choosing

Five passed, so the shortlist is full. WixQA failed a gate under a rule I chose, and it is the
only route found to a test set at half the cost. And no passing candidate
has existing questions with source passages, so whichever is chosen, the
owner writes the gold core.

## Verification of quoted clauses

Before finishing, every URL quoted above was fetched again and each quoted
clause was searched for in the fetched text, after removing HTML tags and
collapsing whitespace (licence files wrap lines; web pages wrap links in
tags). Result: **all quoted clauses found verbatim across 19 URLs; none
marked.** The check ran on 2026-12-11 at 16:50 UTC.

One quotation differs from one of its three sources in typography only, as
noted where it appears: the ShareAlike sentence has a typographic apostrophe
in the Cheat Sheet Series file.

Facts not verified by re-fetching: word and file counts (measured once, from
the clones named above), Stack Exchange API counts (queried once), and the
Hugging Face Hub search results (queried once).
