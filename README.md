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

Scoping. No code yet.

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
| hdb.gov.sg | Not retrievable. Scripted requests receive HTTP 403. | The site blocks automated clients. Do not work around the block. |

For HDB, save the chosen pages by hand from a browser. It is the largest share
of the corpus, so pick its pages carefully and keep the count manageable.

### 2. Build the source list

`data/sources.csv`, committed, one row per page:

| Column | Meaning |
|---|---|
| `url` | Canonical page address |
| `agency` | `hdb`, `cpf`, `iras` or `mas` |
| `topic` | One of the topics in the table above |
| `method` | `fetched` or `saved-by-hand` |
| `retrieved_at` | Date the copy was taken |
| `sha256` | Hash of the raw file, to detect later changes |

Choose pages by reading the sites, not by crawling everything. For CPF and MAS
the sitemaps list every page; filter them by path to the topics above.

### 3. Fetch politely

- One request at a time, at least two seconds apart.
- A user agent that identifies the project.
- Cache every response; never request an unchanged page twice.
- Stop on repeated errors instead of retrying in a loop.

### 4. Store raw and extracted text separately

```
data/
  sources.csv          committed
  raw/<agency>/        original HTML or PDF, untouched, ignored by git
  text/<agency>/       extracted text, ignored by git
```

Keep the raw files unmodified. Extraction will be redone many times as
chunking changes, and each redo should start from the same bytes.

### 5. Record what is missing

Note in `data/sources.csv` or the decisions log any topic with no usable page,
and any page whose content sits in tables, images or PDFs. These are the cases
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
