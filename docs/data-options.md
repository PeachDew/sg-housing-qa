# Data options for the QA project

Result of the research in `docs/data-research-brief.md`, run unattended on
2026-12-11 (UTC, session clock) in two rounds. Round 1 followed the brief as
written. Round 2 followed four decisions the owner made later the same day:
it screened ten more areas, re-screened WixQA, added a multimodal criterion
and re-ranked every passing candidate. Every licence clause and dataset fact
below was read on that date unless a line says otherwise.

**End state: done.** Nineteen candidates screened and one re-screened.
Fourteen pass. The top three by the ranking rule are ViDoRe V3 Industrial
(2024 to 2025 manuals), ViDoRe V3 HR, and the AMI meetings with QMSum
questions. Two of the three are subsets of one benchmark, so section 3 also
names the next two distinct corpora. My single recommendation is ViDoRe V3,
starting on the HR subset; the reasons are in section 3.

**Review page:** <https://claude.ai/artifact/Ms3eomDJZdfkBEdsa8SbJE>
(private to the owner until shared). It shows the screen and the scores below
as a sortable, filterable table that also works on a phone; its source is
`docs/data-options.html`. It makes no claim this file lacks.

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
   have ranked first. See the note under the screen table. Round 2: the owner's
   decision D4 now lets WixQA pass on a defined sample.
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


## Round 2: the owner's decisions and my choices

The owner asked for a second round: find domains that also hold multimodal
data, "not for me to tackle at the start, but as a natural next step" after
text question answering works; screen five to ten more areas by the same
process; present one consolidated finding. Before leaving, the owner settled
four questions (2026-12-11). They are decisions, not mine to reopen.

| # | Question | The owner's decision |
|---|---|---|
| D1 | How much does multimodal content weigh? | A gate for every new area, and a ranking criterion for all candidates, placed fourth: after "mirrors a customer", before "enjoyable". |
| D2 | Which modalities count? | Figures and diagrams; page images and PDFs; UI screenshots; audio and video. |
| D3 | Which domains? | The brief's three, plus customer-support knowledge bases, product manuals, company reports and technical standards. Singapore government content and personal medical, legal or financial advice stay excluded. |
| D4 | The size gate | A corpus over 1,000,000 words may pass on a defined sample: every document its human questions cite, plus a seeded random sample of the rest. It is recorded as "passed on a sample". |

The brief's modality line still governs the start: the project begins on
text, including tables. So every candidate below must work as a text corpus
first, and its non-text content is scored only as a later extension.

The ranking order is now: 1 vouch cheaply, 2 retrieval needed, 3 mirrors a
customer, **MM multimodal extension**, 4 enjoyable, 5 second project. The
brief's numbers are kept for the five original criteria so that round 1's
entries still read correctly.

Choices I made in round 2, numbered on from the seven above:

8. **Gate 7 and the multimodal scale.** D1 needs a test, so I wrote one from
   things that can be counted.
   - *High:* the non-text content ships in the same release under the same
     terms, and either at least 20 existing human questions are labelled as
     needing it, or it is dense (at least one figure per 1,000 words).
   - *Medium:* at least 50 content-bearing figures or recordings come with
     the corpus or are linked from it, but the bar for high is not met: the
     content is thin, or text already in the corpus duplicates it
     (transcripts, subtitles), or it is hosted elsewhere under terms I did
     not read.
   - *Low:* fewer than 50, or none.
   - *Gate 7* (new areas only) is passed at medium or high.
   The threshold of 20 questions is the size of the gold core in round 1.
   Image counts are files with the extensions png, jpg, jpeg, gif, svg and
   webp in the documentation directory named.
9. **Ten areas, no early stop.** The owner asked for five to ten. I screened
   ten and did not stop at five passes, because the purpose was a
   consolidated comparison. The ten were chosen to cover each modality in D2 and each domain in D3: page images of
   company reports, public-sector reports and technical manuals (three
   ViDoRe V3 subsets); diagrams in infrastructure documentation (the serving
   stack, an architecture guide); video with subtitles (a course); audio and
   video (recorded meetings); UI screenshots (GitLab product documentation);
   hardware diagrams (Raspberry Pi documentation); and figures in training
   handbooks (FAA). They are numbered 10 to 19 in the order I planned them.
   With no stop rule, the order does not decide which were examined.
10. **ViDoRe V3 counts as three screens.** Its card describes ten datasets.
    Each has its own source documents, licence and size, so each is a
    separate corpus. I screened three and name the others I opened under
    "named but not screened".
11. **Subsets before samples.** Where a corpus exceeds the size gate I first
    looked for a subset defined by path or by a field in the data, as in
    round 1. I used the owner's sampling rule (D4) only where no such subset
    exists, which is WixQA. A sample keeps a larger share of relevant
    documents than the full corpus has, which makes retrieval easier than it
    really is; a subset of whole documents does not have that defect.
12. **What the first criterion's levels mean.** Stated here because fourteen
    candidates now share one scale. *High:* existing human questions with
    their sources marked cover the test set, so all 75 items are reviewed
    and none written: 75 to 150 minutes. *Medium:* 20 written and 55
    reviewed, 155 to 310 minutes, in a domain the owner knows or with a
    mined route that offsets an unfamiliar one. *Low:* the same minutes in
    an unfamiliar domain with no cheap route.
13. **Breaking a full tie.** One pair ties on all six criteria (ViDoRe V3
    Finance and the AMI meetings). I break such a tie by comparing how firmly each candidate passes the gates, taking
    the gates in the brief's order: the first gate where one pass is firmer
    decides. The licence gate comes first in the brief, and the brief asks
    for data that is "clearly licensed for this use". This rule places the
    AMI meetings above ViDoRe V3 Finance. The opposite order would swap
    them.
14. **Passages cited by existing questions are not the same as passages
    needed.** Where a published question set marks several pages or
    documents as relevant to a question, I report the count as "cite", not
    "need". On inspection, several questions that cite two documents can be
    answered from one.

One estimate from this round was wrong and is corrected below: I first sized
ViDoRe V3 Industrial at about 1.0M words from one block of 251 pages, then
measured all 5,244 pages at 1,725,977. It now passes only on a subset.

## 1. Screen

```mermaid
flowchart TD
  S["Screened: 19<br/>9 in round 1, 10 in round 2<br/>plus WixQA re-screened"]
  S --> F1["Failed gate 1, licence: 3<br/>GitLab handbook<br/>OpenAI API documentation<br/>Azure Architecture Center"]
  S --> F3["Failed gate 3, size: 1<br/>MTRAG Cloud corpus"]
  S --> INC["Screen not completed: 1<br/>FAA handbooks"]
  S --> P["Passed: 14<br/>5 in round 1, 8 in round 2,<br/>WixQA on re-screen"]
  P --> SL["Top three by the rule<br/>ViDoRe V3 Industrial, 2024 to 2025<br/>ViDoRe V3 HR<br/>AMI meetings with QMSum"]
  P --> NX["Ranked 4 to 14<br/>see the scores table"]
```

In screening order. Gates 1 to 6 are the brief's; gate 7 (a real multimodal
extension) applies to round 2's new areas only.

| # | Candidate | Source | Result |
|---|---|---|---|
| 1 | vLLM documentation | `github.com/vllm-project/vllm`, `docs/` | **Passed** |
| 2 | Kubernetes documentation, without generated reference | `github.com/kubernetes/website`, `content/en/docs/` | **Passed** on a path-defined subset: 833,740 of 1,861,154 words |
| 3 | WixQA (Wix help centre and question sets) | `huggingface.co/datasets/Wix/WixQA` | Round 1: **failed gate 3**, about 2.3M words (estimate). Round 2: **passed on a sample** under decision D4: the 340 articles its 400 human-sourced questions cite plus 1,000 seeded-random others, about 0.56M words (estimate). |
| 4 | GitLab handbook | `gitlab.com/gitlab-com/content-sites/handbook` | **Failed gate 1.** GitLab's website terms forbid automated retrieval and reproduction of site content unless a content licence permits it, and the only licence in the repository speaks of "the GitLab Software". |
| 5 | OWASP application security set: ASVS 4.0 and 5.0, Cheat Sheet Series, Web Security Testing Guide | `github.com/OWASP/ASVS`, `/CheatSheetSeries`, `/wstg` | **Passed.** 674,538 words across the three. |
| 6 | Hugging Face Transformers documentation | `github.com/huggingface/transformers`, `docs/source/en/` | **Passed.** 646,972 words. |
| 7 | OpenAI API documentation | `developers.openai.com/api/docs` | **Failed gate 1.** OpenAI's Terms of Use forbid copying its services, which include its websites, and extracting data programmatically. |
| 8 | MTRAG Cloud corpus (IBM Cloud documentation with human-written conversations) | `github.com/IBM/mt-rag-benchmark` | **Failed gate 3.** 57,638 documents in an 18.8 MB compressed file. Not downloaded; at any plausible document length this is several times 1M words (my inference from the count). Not re-screened under D4. |
| 9 | Docker documentation | `github.com/docker/docs`, `content/` | **Passed.** 958,139 words. |
| 10 | ViDoRe V3 HR: 14 European Union publications on employment, as page images with text and human questions | `huggingface.co/datasets/vidore/vidore_v3_hr` | **Passed.** 592,857 words in 1,110 pages. No subset needed. |
| 11 | ViDoRe V3 Finance: six US banks' annual reports (10-K) for 2024 | `huggingface.co/datasets/vidore/vidore_v3_finance_en` | **Passed** on a field-defined subset: the four smaller reports, 951,805 of 1,880,626 words. The source documents' licence rests on the dataset's own statement; the page it cites refused my request. |
| 12 | ViDoRe V3 Industrial: 27 US Air Force technical orders | `huggingface.co/datasets/vidore/vidore_v3_industrial` | **Passed** on a field-defined subset: the 12 manuals dated 2024 or 2025, 930,491 of 1,725,977 words. The source documents carry a public-release statement, quoted from the dataset; the publisher's page refused my request. |
| 13 | LLM serving stack: vLLM, vLLM production stack, KServe, LeaderWorkerSet and the Gateway API Inference Extension | five GitHub repositories, listed in the entry | **Passed.** 818,082 words. |
| 14 | Hugging Face courses: the LLM course with its video subtitles, and the Agents course | `github.com/huggingface/course`, `/agents-course` | **Passed.** 351,646 words. |
| 15 | AMI meeting corpus with QMSum questions: 137 recorded product-design meetings | `github.com/Yale-LILY/QMSum`, `data/Product`; recordings at `huggingface.co/datasets/edinburghcstr/ami` | **Passed**, with the weakest pass of gate 4 in the set: reference answers are annotators' paraphrases. About 0.88M words, estimated from 20 of the 137 meetings. |
| 16 | GitLab product documentation: CI/CD, tutorials, topics, upgrade and release pages | `gitlab.com/gitlab-org/gitlab`, `doc/` | **Passed** on a path-defined subset: 728,326 of 5,156,492 words. |
| 17 | Raspberry Pi documentation | `github.com/raspberrypi/documentation` | **Passed.** 267,628 words. |
| 18 | Azure Architecture Center | `learn.microsoft.com/en-us/azure/architecture/` | **Failed gate 1.** Microsoft Learn's terms limit use to personal, non-commercial use and forbid publishing content from the site. The source repository could not be cloned without credentials. |
| 19 | FAA pilot handbooks | `faa.gov` | **Screen not completed; not counted as a pass.** I found no reuse statement on the page I read, and the handbook is published as chapter files of 6 to 22 MB, above my sample limit, so size was not measured. |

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
- *Azure Architecture Center.* The terms at
  <https://learn.microsoft.com/en-us/legal/termsofuse> say: "Unless otherwise
  specified, the Services are for your personal and non-commercial use. You
  may not modify, copy, distribute, transmit, publicly display, perform,
  reproduce, publish, license, create derivative works from, transfer or
  sell any information, software, products or services obtained from the
  Services (except for your own, personal, non-commercial use) without prior
  written consent from Microsoft." A public portfolio repository that
  publishes excerpts is outside that. `git clone
  https://github.com/MicrosoftDocs/architecture-center` asked for a username,
  so no public source repository was found. I did not look for a separate
  content licence elsewhere.
- *FAA handbooks.* <https://www.faa.gov/web_policies> returned 200 and I
  found no clause about reuse on it. The handbook page lists chapter PDFs of
  6 to 22 MB each. A page I expected to hold published test questions
  returned 404. The corpus may well be usable; this screen does not show it.

**WixQA, re-screened.** Round 1 failed it under my rule that random sampling
to fit the size range lowers the gate. The owner has now allowed a defined
sample (D4), so it passes, and its entry is in section 2. The sample: its 400
human-sourced questions cite 340 distinct articles; those plus 1,000 others
drawn with a fixed seed make 1,340 of the 6,221 articles. The word count is
an estimate, about 0.56M, from the first 4 MB of the article file (cited
articles there average 576 words, all articles 368).

**Named but not screened** (no claim is made about any of them): PyTorch
documentation, LangChain documentation, Anthropic API documentation, Ray
documentation, NIST publications, the IBM REAL-MM-RAG datasets (found in a
Hub search; tagged CDLA-Permissive-2.0), iFixit repair guides, Odoo
documentation, the Blender manual, and the Model Context Protocol
specification. Of the other ViDoRe V3 datasets I read the cards of four and
screened none: pharmaceuticals (52 slide decks from the US Food and Drug
Administration, 2,313 pages), energy, computer science (two OpenStax
textbooks, 1,360 pages) and physics. MTRAG was not re-screened under D4.

## 2. Entries

### Scores at a glance

All fourteen passing candidates, ranked by the owner's order: criterion 1,
then 2, 3, the multimodal extension (MM), 4 and 5. The one full tie (ranks 3
and 4) is broken by choice 13.

| Rank | Candidate | 1. Vouch cheaply | 2. Retrieval needed | 3. Mirrors a customer | MM. Multimodal extension | 4. Enjoyable | 5. Second project | Owner minutes, 75 items |
|---|---|---|---|---|---|---|---|---|
| 1 | ViDoRe V3 Industrial, 2024 to 2025 manuals | high | high | high | high | high | low | 75 to 150 |
| 2 | ViDoRe V3 HR | high | high | high | high | medium | low | 75 to 150 |
| 3 | AMI meetings with QMSum questions | high | high | high | medium | high | low | 75 to 150, upper bound or beyond likely |
| 4 | ViDoRe V3 Finance, four banks | high | high | high | medium | high | low | 75 to 150 |
| 5 | WixQA, sampled | high | medium | medium | medium | high | low | 75 to 150 |
| 6 | Hugging Face courses | high | low | low | medium | medium | medium | 75 to 150 |
| 7 | LLM serving stack | medium | high | high | medium | medium | high | 155 to 310 |
| 8 | vLLM docs | medium | high | medium | medium | medium | high | 155 to 310 |
| 9 | Kubernetes docs | medium | medium | high | medium | medium | high | 155 to 310 |
| 10 | Docker docs | medium | medium | high | medium | medium | medium | 155 to 310 |
| 11 | GitLab CI documentation | medium | medium | high | medium | medium | low | 155 to 310 |
| 12 | Raspberry Pi documentation | medium | medium | medium | high | high | low | 155 to 310 |
| 13 | Hugging Face Transformers docs | medium | medium | medium | low | medium | medium | 155 to 310 |
| 14 | OWASP set | low | medium | high | medium | high | low | 155 to 310, upper half likely |

How to read it:

- **The first criterion now splits the field in two.** Ranks 1 to 6 have
  existing human questions, so the owner reviews 75 items and writes none.
  Ranks 7 to 14 need the round 1 mix of 20 written and 55 reviewed. Because
  the rule ranks by the first criterion, every candidate with an existing
  question set outranks every candidate without one, whatever else is true
  of it.
- **The fifth criterion runs the other way.** No candidate in ranks 1 to 5
  has any link to the second project. The best candidate that does is the
  LLM serving stack at rank 7.
- **The multimodal column changed little among round 1's five.** Each has
  between 90 and 186 figures, which is medium on my scale, except the
  Transformers documentation, which has none.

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
- **Hugging Face terms of service**, <https://huggingface.co/terms-of-service>,
  for the datasets hosted on the Hub (ViDoRe V3, WixQA, the AMI recordings):
  by making a repository public, its owner agrees that "you grant each User a
  perpetual, irrevocable, worldwide, royalty-free, non-exclusive license to
  use, display, publish, reproduce, distribute, and make derivative works of
  your Content through our Services and functionalities;". The terms do not
  name automated download. My reading: the Hub's download API is one of its
  services, so fetching a public dataset through it is the access the host
  provides.
- **Creative Commons legal codes.** Entries from round 2 that rely on CC BY
  4.0 or CC BY-SA 4.0 without a licence file of their own quote the legal
  code at <https://creativecommons.org/licenses/by/4.0/legalcode> or
  <https://creativecommons.org/licenses/by-sa/4.0/legalcode>.
- **Stack Exchange content licence**, <https://stackoverflow.com/help/licensing>:
  "Content contributed on or after 2018-05-02 (UTC) is distributed under the
  terms of" CC BY-SA 4.0. This covers the mined routes in the GitLab and
  Raspberry Pi entries. The API's terms of use were not read; read them
  before mining.

### Round 1 entries: how to read them

The five entries that follow are round 1's, now at ranks 8, 9, 10, 13 and
14. Their text is unchanged except for an added paragraph on the
multimodal extension and, for the three shortlisted in round 1, the
document-link diagram moved here from the old shortlist. Their score lists
keep the brief's five criteria.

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

**Multimodal extension (added in round 2, ranked fourth).** Medium. 90 image
files under `docs/` (design diagrams such as the paged-attention figures,
and deployment screenshots). No audio or video. Enough for a small set of
diagram questions, not more.

**How its documents link** (drawn for round 1's shortlist). Arrows are links
or includes seen in the files; plain and dotted lines join pages that state
different facts about the same thing.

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

**Multimodal extension (added in round 2, ranked fourth).** Medium. 58 image
files under `content/en/docs` and 67 under `static/images/docs`, 125 in
all, against 833,740 words. Not inspected by type.

**How its documents link** (drawn for round 1's shortlist). Arrows are links
or includes seen in the files; plain and dotted lines join pages that state
different facts about the same thing.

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

**Multimodal extension (added in round 2, ranked fourth).** Medium. 95 image
files under `content/`, including network and swarm diagrams and product
screenshots, against 958,139 words.

**How its documents link** (drawn for round 1's shortlist). Arrows are links
or includes seen in the files; plain and dotted lines join pages that state
different facts about the same thing.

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

**Multimodal extension (added in round 2, ranked fourth).** Low. No image
files under `docs/source/en`; the pages embed 34 YouTube videos, which are
not in the repository.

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

**Multimodal extension (added in round 2, ranked fourth).** Medium. 186
image files: 128 in the Cheat Sheet Series repository, 53 under the testing
guide's `document/`, 5 under ASVS `5.0/`. The testing guide's are
screenshots and flow diagrams.

### Round 2 entries: how to read them

Each entry below has the brief's fields plus one more, the multimodal next
step, and its score list includes the multimodal criterion between 3 and 4.
All commands were run and all pages read on 2026-12-11.

### ViDoRe V3: three subsets (ranks 1, 2 and 4)

ViDoRe V3 is a published benchmark for retrieval over "visually-rich
documents". Each of its datasets holds a set of real PDF documents, one row
per page, with the page as an image *and* as text, plus questions with the
relevant pages marked. Three of its datasets were screened. They share one
schema, one licence statement and one way of obtaining them, given first.

**Pitch.** Answer questions over real reports and manuals whose pages come
both as text and as images, using questions people wrote and pages people
marked, so that the same test set later measures what reading the page
image adds.

**What the card says** (dataset card,
<https://huggingface.co/datasets/vidore/vidore_v3_hr/raw/0cdf0979f2c5a0fd3e335e6373b9da48a9fe3bc3/README.md>;
the three cards share this text): "Each query comes with human-verified
relevant pages, bounding box annotations for key elements, and a
comprehensive combined answer from human annotations." The fields I used:

- `corpus`: one row per page, with `image`, `doc_id`, `markdown` (the page's
  text) and `page_number_in_doc`. The original PDFs are in `pdfs/`.
- `queries`: `query`, `language` (six), `query_format` (question,
  instruction or keyword), `query_generator` ("human" or "sdg", the card's
  term for synthetic), `content_type` (Text, Table, Chart, Infographic,
  Image), `raw_answers` ("A list of reference answers written by human
  annotators") and `answer` ("merged from human annotations using an LLM").
- `qrels`: one row per relevant page of a query, with a score of 1 or 2 and
  human-drawn `bounding_boxes`.

**Licence.** Two layers. The card says of the annotations: "All annotations,
query-document relevance judgments (qrels), and related metadata generated
for this corpus are distributed under the Creative Commons Attribution 4.0
International License (CC BY 4.0)." Of the documents it says: "The licensing
status of the original source documents (the corpus) and any parsed text
(`markdown` column in the corpus) are inherited from their respective
publishers. The specific license governing each original document is
provided in the documents_metadata["license"] field of that document's
entry." (Wording from the Industrial card,
<https://huggingface.co/datasets/vidore/vidore_v3_industrial/raw/e26c864724f5dd71a3d7d739272d95637764cee9/README.md>;
the HR and Finance cards set the field name in code markup and are
otherwise identical.) So the questions, answers and page labels are CC BY 4.0, and the
page text and images carry whatever each subset's `license` field says,
given per subset below.

| Use | Clause | Reading |
|---|---|---|
| Automated retrieval | Not addressed by the card. The Hub's terms are quoted under "Licence texts used by more than one entry". | Not addressed; downloading through the Hub is the access the host provides. |
| Storing copies | Annotations: CC BY 4.0 grants the right to "reproduce and Share the Licensed Material, in whole or in part; and". Documents: per subset. | Permitted for the annotations. |
| Sending text to a model or embedding API | Not addressed by name. CC BY 4.0: "The Licensor authorizes You to exercise the Licensed Rights in all media and formats whether now known or hereafter created, and to make technical modifications necessary to do so." | Not addressed; a reproduction on my reading. For page text, per subset. |
| Publishing short excerpts | Questions, reference answers and page identifiers are the annotations: CC BY 4.0, on the condition that begins "If You Share the Licensed Material (including in modified form), You must:" (attribution). | Permitted with attribution. A test set that publishes only questions, answers and page IDs stays inside the CC BY 4.0 layer and quotes no page text. |

**Obtaining it.** The Hub API answered 200 for each dataset. I downloaded the
`queries`, `qrels` and `documents_metadata` files in full (each under 1 MB)
and read only the text columns of the `corpus` files, by HTTP range request,
without fetching the page images. The corpus files are 442 MB (HR), 1.27 GB
(Finance) and 2.05 GB (Industrial), above my sample limit, so the full
download below was **not run**:

```bash
huggingface-cli download vidore/vidore_v3_hr --repo-type dataset --revision 0cdf0979f2c5a0fd3e335e6373b9da48a9fe3bc3
```

- **Pinning.** A dataset commit on the Hub. HR
  `0cdf0979f2c5a0fd3e335e6373b9da48a9fe3bc3`, Finance
  `7f432c176d82e27546501ad8064a713ac3071809`, Industrial
  `e26c864724f5dd71a3d7d739272d95637764cee9`. All three were created
  2025-11-05 and last modified 2026-01-15 (Hub API).
- **Word counts** are whitespace-separated tokens in the `markdown` column,
  over every page.

**Cleaning and what it teaches.** Moderate, and the instructive kind.

- The text track can start from the dataset's `markdown` column or from the
  PDFs in `pdfs/`. The column is machine-extracted and breaks on complex
  layouts. On page 25 of Bank of America's report the two-column text comes
  out interleaved: "We own or lease approximately | 64.2 | square feet in
  over | operations." Parsing the PDF yourself and comparing answer quality
  against the supplied text teaches how much a QA system depends on its
  parser, and it is the measured reason to try page images later.
- A page is the unit of the labels, not a chunk. Pages average 329 to 640
  words depending on the subset, so chunks must map back to page IDs for
  recall@k.
- Relevance has two levels (1 and 2). The owner must decide whether level 1
  counts as a hit and say so.
- Filter to `language = english`, `query_generator = human` and, for the
  first test set, `query_format = question`.

**Routes and the owner's minutes** (the same for the three subsets; pool
sizes are in each subset's block).

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 55 | Human-written questions with marked pages. The owner fully checks 20 of them as the gold core, so nothing is written from scratch. |
| Mined real questions | 0 | |
| Generated from structure | 0 | |
| Drafted by a model, checked by the owner | 10 | Questions that compare two documents; the published sets hold few that truly need two. |
| Unanswerable by construction | 10 | |

75 reviewed at 1 to 2 minutes: **75 to 150 minutes**. A caution on that
rate: the human questions cite 4.4 to 5.1 pages each on average (both
relevance levels). Checking one in two minutes means reading the boxed
regions, not the pages, so expect the upper bound.

**The multimodal next step.** Nothing new to collect. The same questions and
the same page labels are scored again with the page image as the retrieved
unit (an image embedding of each page instead of a text embedding of its
chunks), and answers are generated by a model that reads the image. The
`content_type` field says which questions involve a chart, infographic or
image, so the gain can be reported for exactly those. The benchmark has a
public leaderboard (linked from the card), which gives published numbers to
compare against.

**Why an enterprise AI team would recognise it.** Most enterprise knowledge
sits in PDFs: reports with tables and charts, and manuals with diagrams.
"Which page says so" is the citation a customer's reviewer asks for.

**Main risks, common to the three.**

- It is a public benchmark, on the Hub since 2025-11-05. Models released
  after that may have seen the questions and answers. The brief names this
  risk for existing question sets.
- The `answer` field was merged by a model from the human answers. Review
  against `raw_answers` and the page.
- The test set arrives ready-made, so the project's first stage becomes
  reviewing and filtering rather than constructing. That is cheaper and
  teaches less about writing questions.
- None of the three connects to the second project.

#### ViDoRe V3 HR (rank 2)

- **Documents.** 14 European Union publications on employment and social
  policy, from `op.europa.eu`: among them the Joint Employment Report 2025,
  the Annual Report on Intra-EU Labour Mobility, and two editions of
  Employment and Social Developments in Europe.
- **Size.** 1,110 pages, **592,857 words** (534 per page). No subset needed.
- **Documents' licence.** `license` is `cc-by-4.0` for all 14. The European
  Commission's legal notice at <https://commission.europa.eu/legal-notice_en>
  says: "Unless otherwise indicated (e.g. in individual copyright notices),
  content owned by the EU on this website is licensed under the Creative
  Commons Attribution 4.0 International (CC BY 4.0) licence". The
  Publications Office, which hosts the 14, says at
  <https://op.europa.eu/en/web/about-us/legal-notices/publications-office-of-the-european-union-copyright>:
  "If you would like to reuse them, please check their respective copyright
  notices." and "The use of elements (e.g. text, photos, pictures, graphs,
  etc.) subject to intellectual property rights of third parties requires
  prior authorisation from the copyright owners." I did not open the
  copyright notice inside each of the 14 PDFs. The second sentence matters
  for the multimodal step, where a third party's chart could be published
  as an image.
- **Questions.** 318 in English, 167 of them human. Of the human ones, 108
  are phrased as questions; 68 are labelled text only, 37 text or table
  without a visual, and 62 involve a chart, infographic or image. 116 cite
  more than one page and 6 cite pages in two documents.
- **Example questions** (the first two are the dataset's, with its answers).
  1. *Single document.* "When was the Housing Job Schme introduced in
     Denmark?" (the misspelling is the dataset's). Answer: 2011 as a
     temporary experiment, made permanent in 2018. One page of the
     undeclared care work report; I confirmed the sentence in the page text.
  2. *Several documents.* "Why do men in the EU work fewer part-time jobs
     than women?" The marked pages are in both editions of Employment and
     Social Developments in Europe, so the answer has to reconcile two
     years' reports.
  3. *Unanswerable.* When was the Housing Job Scheme introduced in Sweden?
     The phrase appears on one page of the corpus, and that page is about
     Denmark.
- **Scores.**
  1. *Vouch cheaply:* high. 75 to 150 minutes, all reviewed.
  2. *Retrieval needed:* high. Statistics from reports of 2024 and 2025;
     one answer cites a figure "by March 2025". Specific and recent.
  3. *Mirrors a customer:* high. Fourteen overlapping reports, two editions
     of one, answers that must cite a page.
  - *Multimodal:* high. Page images ship with the corpus, and 62 human
    questions involve a chart, infographic or image, the most of the three.
  4. *Enjoyable:* medium. One sentence explains it (an analyst asks
     questions of EU labour-market reports), but a wrong statistic in a
     briefing is a mild cost.
  5. *Second project:* low.

#### ViDoRe V3 Finance, four banks (rank 4)

- **Documents.** Annual reports (form 10-K) for 2024 from six US banks. The
  full set is 2,942 pages and 1,880,626 words, over the size gate. Card:
  <https://huggingface.co/datasets/vidore/vidore_v3_finance_en/raw/7f432c176d82e27546501ad8064a713ac3071809/README.md>.
- **Subset.** The four smaller reports, selected by `doc_id`: JPMorgan Chase
  (294,521 words), Wells Fargo (231,471), Bank of America (228,895) and
  Morgan Stanley (196,918). **951,805 words** in 1,365 pages. Citigroup
  (532,338) and Goldman Sachs (396,483) are left out.
- **Documents' licence.** `license` reads "Public Domain (Website section of
  https://www.sec.gov/about/privacy-information)" for all six. That page
  returned 403 to my request, and I did not try another way in. So this
  rests on the dataset's statement alone. A 10-K is written by the company
  that files it, and I could not check whether the page's statement extends
  to filings. Gate 1 passes because nothing read forbids a use, not because
  a grant was confirmed.
- **Questions inside the subset.** 180 in English, 127 human, 84 of those
  phrased as questions. Of the 127: 58 text only, 63 text or table without
  a visual, 6 with a chart. 91 cite more than one page; 7 cite two banks'
  reports, though the ones I read can be answered from one.
- **Gate 6.** The questions ask what a filing states. None asks what a
  person should do with their money.
- **Example questions.**
  1. *Single document* (the dataset's). "How many square feet does Bank of
     America own or lease in the U.S. as of December 31, 2024?" Answer:
     approximately 57.9 million. Page 25 of its report.
  2. *Several documents* (mine, as a draft the model route would produce).
     Which occupies more property in total, Bank of America or Wells Fargo?
     Bank of America reports 64.2 million square feet and Wells Fargo's
     table totals 61.3. The unit in Wells Fargo's table is my inference
     from its footnote.
  3. *Unanswerable.* How many square feet does Citigroup own or lease in
     the U.S.? Citigroup's report is outside the subset; one page of the
     subset mentions Citigroup and none gives its floor area.
- **Scores.**
  1. *Vouch cheaply:* high. 75 to 150 minutes, all reviewed.
  2. *Retrieval needed:* high. Exact figures from reports for 2024. Models
     know these banks but not, reliably, a number in a table (my inference).
  3. *Mirrors a customer:* high. Four documents with the same sections, so
     the retriever must pick the right company's page.
  - *Multimodal:* medium. Page images ship with the corpus, but only 6
    human questions in the subset involve a chart. The step would mostly
    test reading tables from images.
  4. *Enjoyable:* high. One sentence, and a wrong figure from an annual
     report is an obvious failure.
  5. *Second project:* low.

#### ViDoRe V3 Industrial, 2024 to 2025 manuals (rank 1)

- **Documents.** 27 US Air Force technical orders from `robins.af.mil`:
  manuals on aircraft fuel servicing, vehicle storage and marking, metal
  alloys and machinery safety, among other subjects, dated 1999 to 2025. The
  full set is 5,244 pages and 1,725,977 words, over the size gate.
- **Subset.** The 12 manuals whose `doc_year` is 2024 or 2025: **930,491
  words** in 2,662 pages. These are the most recently issued manuals in the
  set.
- **Documents' licence.** `license` begins: "DISTRIBUTION STATEMENT A: : All
  technical orders (TOs) posted here are approved for public release;
  distribution is unlimited, as certified by Public Affairs (PA) Case
  Number displayed on each document." This is a statement about release and
  distribution, quoted from the dataset. The publisher's page returned 403
  to my request, so I did not confirm it at source.
- **Questions inside the subset.** 134 in English, 106 human, 68 of those
  phrased as questions. Of the 106: 65 text only, 16 text or table without
  a visual, 24 with an infographic or image. 68 cite more than one page.
  **None cites two manuals**: all 11 human questions that do so in the full
  set involve an older manual. Gate 5 passes on the multi-page questions,
  and cross-manual questions come from the model-drafted route.
- **An alternative under D4.** Sampling pages instead keeps all 177 human
  questions: the 670 pages they cite (260,065 words) plus a seeded sample of
  the other 4,574 pages. I prefer whole manuals; a manual with pages
  missing is an odd thing to chunk and to explain.
- **Example questions** (the dataset's, with its answers).
  1. *Single document.* "What is the minimum required timeframe for a
     visual check of vehicles in Level A storage?" Answer: at least every 90
     days. A table row in TO 36-1-191; I confirmed it in the page text.
  2. *Several pages.* "Are the HF radios/radar prohibited within 300 feet
     unless technical orders specify exceptions?" Answer: yes, with an
     exception for satellite radios whose antenna points at least 10
     degrees above the horizon. Two pages of TO 00-25-172, 49 pages apart.
  3. *Unanswerable in the subset.* "What is the vapor pressure at 100°F as
     mentioned in the AFTF technical manual?" The dataset's answer, 196
     psi, is on a page of a 2015 manual outside the subset. Two pages of
     the subset mention vapor pressure; neither contains 196.
- **Scores.**
  1. *Vouch cheaply:* high. 75 to 150 minutes, all reviewed.
  2. *Retrieval needed:* high. Obscure procedural detail, revised in 2024
     and 2025.
  3. *Mirrors a customer:* high. A set of manuals with companion
     checklists, tables and diagrams; the answer must name the manual and
     page.
  - *Multimodal:* high. Page images ship with the corpus, and 24 human
    questions in the subset (40 in the full set) involve an infographic or
    image.
  4. *Enjoyable:* high. A mechanic asks the manual a question, and a wrong
     answer is a wrong procedure on an aircraft.
  5. *Second project:* low.

### LLM serving stack (rank 7)

**Pitch.** Answer an operator's questions about serving language models on
Kubernetes from the documentation of five open-source projects that build on
each other, where the answer often sits half in one project and half in
another.

**The five sources.** Sizes are `wc -w` over Markdown and reStructuredText
source.

| Project | Repository and path | HEAD (date) | Words | Image files |
|---|---|---|---|---|
| vLLM | `vllm-project/vllm`, `docs/` | `d37875e` (2026-12-11) | 329,406 | 90 |
| vLLM production stack | `vllm-project/production-stack`, `docs/source/` and `tutorials/` | `405a2fa` (2026-11-06) | 60,654 | 9 |
| KServe | `kserve/website`, `docs/` | `4335e79` (2026-12-11) | 382,757 | 36 |
| LeaderWorkerSet | `kubernetes-sigs/lws`, `site/content/` | `1765cbd` (2026-12-10) | 35,973 | 13 |
| Gateway API Inference Extension | `kubernetes-sigs/gateway-api-inference-extension`, `site-src/` | `f627468` (2026-11-24) | 9,292 | 7 |
| **Total** | | | **818,082** | **155** |

Image files are counted in the path shown, except the production stack,
where the 9 are in the whole repository.

**Licence.** Apache-2.0 for all five. The four new licence files, each read
2026-12-11 and each containing the three clauses quoted in the vLLM entry:

- <https://raw.githubusercontent.com/vllm-project/production-stack/405a2fa79992754d31f754c31b1eabb7183a540e/LICENSE>
- <https://raw.githubusercontent.com/kserve/website/4335e79794419d0bffdfa8f20ec0fa38369f9030/LICENSE>
- <https://raw.githubusercontent.com/kubernetes-sigs/lws/1765cbdad4d7a4ee11e1ec72d473c2833c7ee625/LICENSE>
- <https://raw.githubusercontent.com/kubernetes-sigs/gateway-api-inference-extension/f6274684049e1fdda587d8adfe6d7f07032c083e/LICENSE>

The four uses read exactly as in the vLLM entry's table: automated retrieval
not addressed (GitHub's policy applies), storing permitted, sending to a
model API not addressed by name and covered by the reproduce grant on my
reading, publishing excerpts permitted on condition of shipping the licence
and stating changes.

**Obtaining it.** One shallow, blob-filtered clone per repository, for
example:

```bash
git clone --depth 1 --filter=blob:none https://github.com/kserve/website
```

All five succeeded 2026-12-11.

- **Pinning.** A commit hash per repository. Release tags exist for vLLM
  (`v0.35.0`), the production stack (`vllm-stack-0.1.14`), LeaderWorkerSet
  (`v1.1.0`) and the inference extension (`v1.6.2`). The KServe website
  repository has no tags; it keeps past versions as directories instead
  (`versioned_docs`, 0.16 to 0.21).
- **Sample inspected.** KServe
  `docs/model-serving/generative-inference/overview.md`, and the files that
  mention vLLM: 39 in the KServe docs, 26 in the LeaderWorkerSet and
  inference-extension docs.

**Cleaning and what it teaches.** Substantial.

- Five repositories with different layouts and two markup languages
  (Markdown, and reStructuredText in the production stack). One
  loader per source, one common document format: this is the multi-source
  ingestion work the brief's customer problem describes.
- KServe's `versioned_docs` repeats the documentation for six releases. Index
  one and the corpus is as counted; index several and the same page exists
  six times with small differences, which is the version-resolution problem
  in its plainest form.
- Everything listed for vLLM in its own entry applies to that part.

**Example questions.**

1. *Single document.* Which `dtype` does KServe recommend for CPU deployments
   of its Hugging Face runtime, and why? Answer: `--dtype=bfloat16`,
   because "The default `float16` can cause numerical instability on CPUs
   without native FP16 support."
   `kserve/website`, `docs/model-serving/generative-inference/overview.md`.
2. *Several documents.* When KServe serves a text-generation model, which
   engine runs it, and what does that engine's GPU memory fraction default
   to on a CUDA GPU? Answer: the Hugging Face runtime "uses vLLM backend
   engine" (KServe, same file); `gpu_memory_utilization` defaults to 1.0
   (vLLM, `docs/configuration/optimization.md`).
3. *Unanswerable.* What does LeaderWorkerSet set `gpu_memory_utilization`
   to? The term appears in no file of the LeaderWorkerSet or
   inference-extension docs.

**Routes and the owner's minutes.** As for vLLM: no existing question set
was found for vLLM in round 1 and none was searched for the other four; 15
items from vLLM's support tables, 30 drafted by a model (15 of them across
two projects), 20 written by the owner, 10 unanswerable. **155 to 310
minutes**, lower half likely because the owner's second project uses this
stack.

**The multimodal next step.** 155 image files, mostly architecture diagrams
(for example KServe's data-plane and canary-routing figures, and the
inference gateway's architecture diagram). A small set of questions whose
answer is only in a diagram ("which component receives the request first?")
is possible. It would be about 20 questions the owner writes, not a labelled
set.

**Why an enterprise AI team would recognise it.** A platform team assembles
its serving stack from several projects and nobody documents the joins. The
questions that hurt are the ones that cross a boundary: a KServe setting
that is really a vLLM flag.

**Main risk.** The owner builds the test set from nothing, as for every
round 1 candidate. And five fast-moving repositories must be pinned
together; a question written against one commit set can be wrong at the
next.

**Scores.**

1. *Vouch cheaply:* medium. 155 to 310 minutes, known domain, no existing
   questions.
2. *Retrieval needed:* high. All five HEAD commits are from the last five
   weeks, three of them from the last two days.
3. *Mirrors a customer:* high. Five sources that reference each other, and
   one of them versioned in place.
- *Multimodal:* medium. 155 diagrams, no labelled questions.
4. *Enjoyable:* medium. A wrong setting has a visible cost; the audience is
   specialist.
5. *Second project:* high. vLLM and Kubernetes are both named in it, and
   this is the documentation the owner will need there.

### Hugging Face courses (rank 6)

**Pitch.** A study assistant for Hugging Face's LLM course and Agents
course that answers from the chapter text and the lecture subtitles, and is
tested with the courses' own quiz questions.

**Licence.** Apache-2.0 for both repositories, each licence file read
2026-12-11 and containing the clauses quoted in the vLLM entry:

- <https://raw.githubusercontent.com/huggingface/course/8b893f0ede6c781045692a7f892f25a0c92b4805/LICENSE>
- <https://raw.githubusercontent.com/huggingface/agents-course/cab39fb8dc2e9ea60fa356040c7e8f6e5bbd196a/LICENSE>

The four uses read as in the vLLM entry. The licence covers what is in the
repositories: chapter text, quizzes and subtitle files. It does not cover
the lecture videos, which are on YouTube, or the images, which the chapters
link from the Hugging Face Hub. I read neither site's terms for that
content.

**Obtaining it.**

```bash
git clone --depth 1 --filter=blob:none https://github.com/huggingface/course
```

```bash
git clone --depth 1 --filter=blob:none https://github.com/huggingface/agents-course
```

Both succeeded 2026-12-11.

- **Size and format.** LLM course: `chapters/en` holds 104 MDX files,
  174,643 words; `subtitles/en` holds the lecture subtitles, 118,407 words
  in `.srt` files. Agents course: `units/en` holds 77 files (74 MDX), 58,596
  words. **351,646 words** in all.
- **Pinning.** Commit hashes: course `8b893f0` (2026-10-06), agents course
  `cab39fb` (2026-11-27). Neither repository has tags.
- **Sample inspected.** `chapter1/7.mdx` (a quiz), `chapter2/5.mdx`,
  `chapter2/8.mdx`, `chapter11/4.mdx`, and one subtitle file.

**Cleaning and what it teaches.** Light to moderate. MDX components carry
content: quizzes are `<Question>` blocks with choices, an explanation per
choice and a `correct: true` flag. Subtitle files are timed fragments of a
few words each that must be joined into passages and tied to their chapter.
Joining them teaches how to index transcripts.

**Example questions.**

1. *Single document.* By what factor did LoRA reduce trainable parameters
   when applied to GPT-3 175B, according to the course? Answer: 10,000
   times, with GPU memory reduced 3 times. `chapters/en/chapter11/4.mdx`.
2. *Several documents.* In an attention mask, which value marks a token to
   be ignored, and which tokenizer flag adds the padding that makes the
   mask necessary? Answer: 0 (`chapters/en/chapter2/5.mdx`); `padding=True`
   (the subtitles of the "batching inputs together" lecture).
3. *Unanswerable.* How does the course say to deploy a model with Triton?
   "Triton" appears in no chapter or unit file.

**Routes and the owner's minutes.**

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 45 | 172 quiz questions written by the course authors (133 in the LLM course, 39 in the Agents course), each with its correct choice and an explanation. A quiz sits in the chapter it tests but does not point at a passage; a model proposes the passage and the owner checks it. 20 of the 45 are fully checked as the gold core. |
| Mined real questions | 0 | The course forum was not examined. |
| Generated from structure | 0 | |
| Drafted by a model, checked by the owner | 20 | Chapter and subtitle pairs. |
| Unanswerable by construction | 10 | |

75 reviewed at 1 to 2 minutes: **75 to 150 minutes**, in a domain the owner
knows.

**The multimodal next step.** 99 distinct lecture videos are embedded in the
chapters, and the chapters link 116 images (the Agents course a further
112). The step is to answer from the lectures themselves: transcribe the
audio and compare against the supplied subtitles, or read the slides in the
video frames. The subtitles already hold the spoken content, so this adds a
pipeline more than new facts.

**Why an enterprise AI team would recognise it.** Internal training material
with recorded sessions is a common request: "what did the onboarding course
say about X?"

**Main risk.** A model answers most of these questions without retrieval.
The material teaches widely known libraries, so the project would show
little gain from its central component.

**Scores.**

1. *Vouch cheaply:* high. 75 to 150 minutes, known domain, quiz items with
   answers.
2. *Retrieval needed:* low. Introductory material on famous libraries. The
   repository's last commit is 2026-10-06, but I did not date its chapters.
3. *Mirrors a customer:* low. One publisher's teaching text, no versions.
- *Multimodal:* medium. Videos and images exist in number but are hosted
  outside the repositories, and the subtitles duplicate the audio.
4. *Enjoyable:* medium. Easy to explain; a wrong answer misleads a learner.
5. *Second project:* medium. Chapter 11 covers LoRA fine-tuning and
   `chapter2/8.mdx` compares TGI, vLLM and llama.cpp for serving, but it is
   introductory.

### AMI meetings with QMSum questions (rank 3)

**Pitch.** Answer "what did the team decide, and why?" over the transcripts
of 137 recorded product-design meetings, held in series of four, where a
later meeting can overturn an earlier one, and the recordings exist for
when the text version works.

**What it is.** Two public resources that fit together.

- The **AMI Meeting Corpus**, from the University of Edinburgh
  (<https://groups.inf.ed.ac.uk/ami/corpus/>): "a multi-modal data set
  consisting of 100 hours of meeting recordings." "Around two-thirds of the
  data has been elicited using a scenario in which the participants play
  different roles in a design team, taking a design project from kick-off
  to completion over the course of a day."
- **QMSum** (`github.com/Yale-LILY/QMSum`), whose README
  (<https://raw.githubusercontent.com/Yale-LILY/QMSum/83d7768c1f2b4dfeb091385d3dc7e239b8e5bb7e/README.md>)
  calls it "a new
  human-annotated benchmark for query-based multi-domain meeting
  summarization task, which consists of 1,808 query-summary pairs over 232
  meetings in multiple domains." Its `data/Product/all` directory holds 137
  meeting files. Each has the transcript as a list of speaker turns, and
  questions with an answer and the turn ranges that support it.

QMSum's README does not name the source of its Product meetings. I
identified them as AMI meetings from the file names (`ES2002a` and so on,
the same identifier form as `meeting_id` in the AMI dataset on the Hub) and
from their content, a remote-control design project. That identification is
my inference from those two facts.

**Licence.**

- AMI, <https://groups.inf.ed.ac.uk/ami/corpus/license.shtml>: "The AMI
  corpus and its annotations are released under the Creative Commons
  Attribution 4.0 license agreement (also called CC BY 4.0)." The page
  reproduces the legal code.
- QMSum,
  <https://raw.githubusercontent.com/Yale-LILY/QMSum/83d7768c1f2b4dfeb091385d3dc7e239b8e5bb7e/LICENSE>:
  the MIT licence, which grants rights "to use, copy, modify, merge,
  publish, distribute, sublicense, and/or sell copies of the Software". It
  speaks of "this software and associated documentation files"; reading
  the data files in the repository as covered is my inference.

| Use | Clause | Reading |
|---|---|---|
| Automated retrieval | Not addressed by either licence. GitHub's policy and the Hub's terms are quoted under "Licence texts used by more than one entry". | Not addressed; cloning and Hub download are the access the hosts provide. |
| Storing copies | AMI: the right to "reproduce and Share the Licensed Material, in whole or in part; and". QMSum: "use, copy, modify". | Permitted. |
| Sending text to a model or embedding API | Not addressed by name. AMI: "The Licensor authorizes You to exercise the Licensed Rights in all media and formats whether now known or hereafter created, and to make technical modifications necessary to do so." | Not addressed; a reproduction on my reading. |
| Publishing short excerpts | AMI: on the condition that begins "If You Share the Licensed Material (including in modified form), You must:" (attribution). QMSum: "publish, distribute", with the copyright notice kept. | Permitted with attribution to both. |

**Obtaining it.**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/Yale-LILY/QMSum
```

```bash
git -C QMSum sparse-checkout set data/Product
```

The clone succeeded 2026-12-11. Within my sample limit I fetched 20 of the
137 meeting files (the first 20 by name, all from the `ES` series).

- **Size and format.** 137 JSON files, 11,290,234 bytes (`git ls-tree -l`).
  The 20 files I read hold 128,566 transcript words. Scaling by bytes gives
  **about 0.87M words** for the 137, an estimate. If the true figure is over
  1,000,000, drop the `IS` or `TS` series by file name.
- **Pinning.** QMSum commit `83d7768c1f2b4dfeb091385d3dc7e239b8e5bb7e`
  (2023-08-29); the repository is static. The recordings:
  `huggingface.co/datasets/edinburghcstr/ami`, commit
  `46f28f2503e2ec48f8867a84eef356c70476beab` (last modified 2026-01-13),
  tagged `cc-by-4.0`, not gated (Hub API). I did not download audio.
- **Sample inspected.** `ES2002a` to `ES2002d` (one team's four meetings)
  and the question lists of all 20 files.

**Cleaning and what it teaches.** Moderate.

- Transcripts are spoken language: fillers, false starts and markers such
  as `{vocalsound}` and `{disfmarker}`, with spaces before punctuation.
  Deciding what to strip before embedding, and measuring whether it helps,
  is a clean small experiment.
- The unit is a speaker turn, often a few words. Chunking by a fixed number
  of turns, by speaker change or by topic gives different retrieval
  results. Each file carries a `topic_list` with turn ranges to chunk by.
- Meetings come in series (`ES2002a` to `ES2002d`). A fact stated in the
  first meeting can be changed in the fourth, so the corpus has the
  version rule gate 4 asks for: the later meeting governs.

**Example questions.**

1. *Single document.* What selling price and production cost does the brief
   give for the remote control in the team's first meeting? Answer: 25 Euro
   and 12.50 Euro. `ES2002a`, turns 109 and 112 ("we're gonna be selling
   this remote control for twenty five Euro"; "production cost is twelve
   fifty").
2. *Several documents.* Did the final design stay within the production
   cost set at the kick-off? Answer: yes. The cost is set in `ES2002a`; in
   `ES2002d` the project manager says "now we're under budget" after a
   feature is removed, and later "are the costs within the budget , yes
   they are".
3. *Unanswerable.* What warranty period did the team agree? The word
   "warranty" appears in none of the 20 files I read. The other 117 were
   not checked.

One of QMSum's own questions, for comparison: "What's the conclusion on the
age group when discussing the target group and why?" (`ES2002b`). Its
answer is two sentences of paraphrase, supported by turns 266 to 279.

**Routes and the owner's minutes.**

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 55 | The 20 files hold 124 specific questions, 6.2 per meeting, so roughly 850 across 137 (estimate). 87 of the 124 ask what, why or how; 37 ask for a summary and do not suit gate 4. The owner fully checks 20 as the gold core. |
| Mined real questions | 0 | |
| Generated from structure | 0 | |
| Drafted by a model, checked by the owner | 10 | Questions across two meetings of one series. |
| Unanswerable by construction | 10 | |

75 reviewed at 1 to 2 minutes: **75 to 150 minutes** by the brief's rate. I
expect more. The supporting span of a what, why or how question has a
median of 370 words (a quarter exceed 616), and the reference answer is a
paraphrase, so checking one means reading a page of dialogue and judging a
summary.

**The multimodal next step.** The meetings were recorded with "close-talking
and far-field microphones, individual and room-view video cameras,
projection, a whiteboard, individual pens" (AMI site). The Hub dataset
serves the audio in segments with the reference words and timings. The step
is to rebuild the index from the audio with a speech recogniser instead of
the human transcript, and measure how far answer quality falls; the
standard measure of the recogniser's own error is word error rate. A
second step uses what the transcript lacks: the slides and the whiteboard.
No existing question is labelled as needing them, which is why this scores
medium rather than high.

**Why an enterprise AI team would recognise it.** "What did we decide in
that meeting?" is among the first things a company asks of an assistant,
and the correct answer depends on which meeting came last.

**Main risks.**

- Gate 4 is passed weakly. Reference answers are paraphrases written by
  annotators, not sentences in the text, so "correct" needs a judge and the
  owner's hand labels will disagree with it more often than on factual
  corpora.
- The meetings are staged: participants play roles in a design exercise.
  The language is real speech, but the stakes are not.
- QMSum has been public since at least 2023, so models may have seen its
  questions and answers.
- The size is an estimate from 20 files of one series.

**Scores.**

1. *Vouch cheaply:* high. Existing human questions with marked spans; 75 to
   150 minutes by the brief's rate, with the caution above.
2. *Retrieval needed:* high. What one team said in one meeting is not
   something a model can know without the transcript.
3. *Mirrors a customer:* high. Many near-identical projects (each team
   designs the same product), four meetings each, later ones superseding
   earlier ones.
- *Multimodal:* medium. Audio and video exist for every meeting under the
  same licence, but the transcript already holds what was said.
4. *Enjoyable:* high. One sentence explains it, and a wrong answer
   misreports a decision.
5. *Second project:* low.

### GitLab CI documentation (rank 11)

**Pitch.** Answer a developer's questions about GitLab CI/CD for a stated
GitLab version, subscription tier and hosting type, since all three change
the answer.

**Licence.** CC BY-SA 4.0. The repository's licence file,
<https://gitlab.com/gitlab-org/gitlab/-/raw/caaa7e0c3384182eff48fbd1a392c7712b64e4fd/LICENSE>,
says: "All content residing under the "doc/" directory of this repository
is licensed under "Creative Commons: CC BY-SA 4.0 license"."

| Use | Clause | Reading |
|---|---|---|
| Automated retrieval | GitLab's website terms (quoted in section 1) prohibit automated retrieval of site content "unless otherwise permitted under applicable content licensing permissions." | Addressed, and permitted on my reading: the content licence above is such a permission, and the copy is a `git clone` of a public project, not a crawl of the documentation site. This is the same clause that failed the handbook, which has no content licence. |
| Storing copies | CC BY-SA 4.0 legal code: the right to "reproduce and Share the Licensed Material, in whole or in part; and" | Permitted. |
| Sending text to a model or embedding API | Not addressed by name. "The Licensor authorizes You to exercise the Licensed Rights in all media and formats whether now known or hereafter created, and to make technical modifications necessary to do so." | Not addressed; a reproduction on my reading. |
| Publishing short excerpts | "produce, reproduce, and Share Adapted Material." with attribution, and: "The Adapter’s License You apply must be a Creative Commons license with the same License Elements, this version or later, or a BY-SA Compatible License." | Permitted. A published test set that adapts the text must itself be CC BY-SA 4.0, as for the OWASP set. |

**Obtaining it.**

```bash
git clone --depth 1 --filter=blob:none --sparse https://gitlab.com/gitlab-org/gitlab.git
```

```bash
git -C gitlab sparse-checkout set doc
```

Succeeded 2026-12-11. HEAD was `caaa7e0c3384182eff48fbd1a392c7712b64e4fd`
(2026-12-11).

- **Size and format.** `doc/` holds 3,203 Markdown files, 5,156,492 words.
  The path-defined subset: `doc/ci` 290,290 words, `doc/releases` 199,575,
  `doc/update` 117,448, `doc/tutorials` 62,247, `doc/topics` 58,766.
  **728,326 words.** It is CI/CD with the pages that date it: release
  notes, upgrade notes and deprecations.
- **Pinning.** A commit hash. My tag listing returned nothing, so I did not
  confirm how releases are marked.
- **Sample inspected.** `doc/ci/yaml/_index.md`,
  `doc/ci/jobs/job_artifacts.md`, `doc/update/deprecations.md`.

**Cleaning and what it teaches.** Substantial, in a useful way.

- Conditions live in markup. A page or section opens with a `details`
  block giving its tier and offering. In the subset, 223 files carry the
  line "Tier: Free, Premium, Ultimate", 86 "Tier: Premium, Ultimate" and 63
  "Tier: Ultimate". `doc/ci` has
  177 `history` blocks recording the version, and often the feature flag,
  at which a behaviour changed. One reads: "Support for `timeout`
  introduced … in GitLab 19.6 with a feature flag named
  `ci_default_timeout_inheritance`". Turning these into metadata on each
  chunk teaches filtered retrieval.
- Links leave the subset. Many answers end "see the administration page",
  and that page is outside the five directories. This yields unanswerable
  questions without inventing anything.
- 18 files contain Mermaid diagrams as text.

**Example questions.**

1. *Single document.* How many jobs can one job list under `needs`? Answer:
   50 on GitLab.com; on GitLab Self-Managed and GitLab Dedicated the
   default is 50 and can be changed. `doc/ci/yaml/_index.md`.
2. *Several documents.* A job sets `artifacts:expire_in: 1 week`. Are the
   artifacts of the latest successful pipeline deleted after a week?
   Answer: no, unless keeping the latest artifacts is disabled. The keyword
   reference says `expire_in` "does not affect" artifacts from the latest
   job (`doc/ci/yaml/_index.md`), and the job artifacts page says artifacts
   kept by that setting "ignore `expire_in`" (`doc/ci/jobs/job_artifacts.md`).
3. *Unanswerable in the subset.* Where in the Admin area is the `needs`
   limit changed? The subset links to
   `doc/administration/cicd/limits.md`, which holds the steps and is outside
   it. No file in the subset contains that page's heading.

**Routes and the owner's minutes.**

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 0 | None searched for. |
| Mined real questions | 10 | Stack Overflow has 8,884 questions tagged `gitlab-ci`, 3,609 with an accepted answer, 57 of those created since 2025-01-01 (Stack Exchange API). Each needs checking against the pinned docs. |
| Generated from structure | 15 | History blocks and tier lines parse into rows of feature, version, flag and tier. |
| Drafted by a model, checked by the owner | 20 | |
| Gold core, written by the owner | 20 | |
| Unanswerable by construction | 10 | |

20 written plus 55 reviewed: **155 to 310 minutes**.

**The multimodal next step.** 189 image files in the subset (96 under
`doc/ci`, 77 under `doc/tutorials`, 15 under `doc/topics`, 1 under
`doc/update`), many of them screenshots of the product's screens, such as
the steps of a cloud deployment. Questions of the form "which button, on
which screen" need them. It would be a set the owner writes.

**Why an enterprise AI team would recognise it.** A vendor's support desk
answers for many versions, plans and deployment types at once. "It depends
on your tier" is the realistic answer, and a system that ignores the
condition is confidently wrong.

**Main risk.** Models know GitLab CI well, as they know Kubernetes. The
gain from retrieval sits in version-specific and tier-specific items, and
the test set must be weighted toward them. ShareAlike reaches the published
test set.

**Scores.**

1. *Vouch cheaply:* medium. 155 to 310 minutes, known domain, a mined route
   and a structured route.
2. *Retrieval needed:* medium. The basics are old and well known; the
   history blocks reach GitLab 19.6 and HEAD is from the day of the clone.
3. *Mirrors a customer:* high. Versions, tiers, hosting types, deprecations
   and release notes that supersede older text.
- *Multimodal:* medium. 189 images, no labelled questions.
4. *Enjoyable:* medium. A wrong answer breaks a pipeline; the audience is
   developers.
5. *Second project:* low. CI is part of this project's own plan, but the
   second project does not name it.

### Raspberry Pi documentation (rank 12)

**Pitch.** Answer a maker's hardware questions from Raspberry Pi's official
documentation, where the answer differs by board model and a wrong one can
destroy the board.

**Licence.** CC BY-SA 4.0, with an inconsistency to know about. The licence
file,
<https://raw.githubusercontent.com/raspberrypi/documentation/743d086def0d86e651ec1db7666ba1e4fdcd0ce1/LICENSE.md>,
opens with a sentence that names "Creative Commons Attribution 4.0
International Licence" but links to the BY-SA deed, and the text that
follows is headed "Creative Commons Attribution-ShareAlike 4.0
International". I treat it as BY-SA, the stricter reading.

| Use | Clause | Reading |
|---|---|---|
| Automated retrieval | Not addressed by the licence. GitHub's policy is quoted above. | Not addressed; cloning is not forbidden by the host's terms. |
| Storing copies | "reproduce and Share the Licensed Material, in whole or in part; and" | Permitted. |
| Sending text to a model or embedding API | Not addressed by name. "The Licensor authorizes You to exercise the Licensed Rights in all media and formats whether now known or hereafter created, and to make technical modifications necessary to do so." | Not addressed; a reproduction on my reading. |
| Publishing short excerpts | "produce, reproduce, and Share Adapted Material." with attribution and the ShareAlike condition. | Permitted. A published test set that adapts the text must be CC BY-SA 4.0. |

**Obtaining it.**

```bash
git clone --depth 1 --filter=blob:none https://github.com/raspberrypi/documentation
```

Succeeded 2026-12-11. HEAD was `743d086def0d86e651ec1db7666ba1e4fdcd0ce1`
(2026-12-08).

- **Size and format.** `documentation/asciidoc` holds 308 AsciiDoc files,
  **267,628 words**, in five sections: computers, accessories,
  microcontrollers, services, security. 600 image files sit under
  `documentation/`.
- **Pinning.** A commit hash.
- **Sample inspected.** `computers/raspberry-pi/gpio-on-raspberry-pi.adoc`,
  `power-supplies.adoc`, `bootflow-eeprom.adoc`,
  `computers/configuration/reference.adoc`.

**Cleaning and what it teaches.** Moderate. AsciiDoc, not Markdown: 250
`include::` directives assemble pages from parts, tables use AsciiDoc's
cell syntax (236 tables by delimiter count), and there are 342 `image::`
macros, 168 of them with alt text. An AsciiDoc parser, or a conversion step, is needed before
chunking. Resolving the includes teaches the same lesson as vLLM's
snippets.

**Example questions.**

1. *Single document.* At what voltage do the GPIO pins operate, and are
   they 5 V tolerant? Answer: 3.3 V, and no.
   `computers/raspberry-pi/gpio-on-raspberry-pi.adoc`.
2. *Several documents.* On a Raspberry Pi 5 with a 3 A power supply, what
   is the USB current limit, and will it boot from USB? Answer: 600 mA
   (`power-supplies.adoc`, a table); USB boot is disabled by default with a
   3 A supply unless `usb_max_current_enable=1` is set
   (`bootflow-eeprom.adoc`).
3. *Unanswerable.* How do I program an ESP32 with the Debug Probe? "ESP32"
   appears in no file under `documentation/asciidoc`.

**Routes and the owner's minutes.**

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 0 | None searched for. |
| Mined real questions | 10 | Raspberry Pi Stack Exchange has 13,627 questions with an accepted answer, 92 of them created since 2025-01-01 (Stack Exchange API). Few will cite a documentation section; each needs checking. |
| Generated from structure | 10 | Per-model tables, such as power supply and USB current by board. |
| Drafted by a model, checked by the owner | 25 | |
| Gold core, written by the owner | 20 | |
| Unanswerable by construction | 10 | |

20 written plus 55 reviewed: **155 to 310 minutes**.

**The multimodal next step.** The strongest of the documentation
candidates: 600 images for 267,628 words, more than two per 1,000 words,
all in the repository under its licence. The directories with most images are the camera, single-board
computer, compute module and Connect service sections. I did not find a fact that is stated
only in a figure: on the GPIO page the pin mapping appears both in the
pinout diagram and in a table. Such facts probably exist in the mechanical
drawings and wiring figures, but that is my expectation, not something I
checked. The owner would write that test set.

**Why an enterprise AI team would recognise it.** It is a product manual for
a family of hardware models. Field-service and support teams ask the same
shape of question: which model, which revision, which part.

**Main risk.** The domain is outside the brief's two tooling domains, and
whether the owner wants to learn it is theirs to say. The boards are
popular, so models answer common questions unaided; the gain sits in
per-model detail and recent boards.

**Scores.**

1. *Vouch cheaply:* medium. 155 to 310 minutes. Hardware is not one of the
   owner's stated domains; the mined route and the tables offset that.
2. *Retrieval needed:* medium. Well-known product; details differ by model
   and the tables include boards as recent as the Pi 500+.
3. *Mirrors a customer:* medium. One publisher, many models whose answers
   differ.
- *Multimodal:* high, on density alone: more than two figures per 1,000
  words, in the repository. No question is labelled as needing one.
4. *Enjoyable:* high. Anyone understands it, and the cost of a wrong answer
   is a dead board.
5. *Second project:* low.

### WixQA, sampled (rank 5)

**Pitch.** Answer real customers' support questions about the Wix website
builder from its help centre, tested with questions taken from actual
support tickets and chats.

**Licence.** The dataset card,
<https://huggingface.co/datasets/Wix/WixQA/raw/d662dc42479c14e202eccd832f8c4b66a035c4cc/README.md>,
says: "Released under the **MIT License**. Cite “Wix.com AI Research” when
using the data." The card does not reproduce the licence text, so the four
uses rest on that one sentence and on what the MIT licence is generally
understood to grant; I quote no MIT clause for this dataset because none
appears in it.

| Use | Clause | Reading |
|---|---|---|
| Automated retrieval | Not addressed by the card. The Hub's terms are quoted above. | Not addressed; Hub download is the access the host provides. |
| Storing copies | "Released under the **MIT License**." | Permitted on the usual reading of MIT. |
| Sending text to a model or embedding API | Not addressed. | Not addressed. |
| Publishing short excerpts | The same sentence, with its request to cite "Wix.com AI Research". | Permitted with the citation. |

**Obtaining it.** The dataset is on the Hub at commit
`d662dc42479c14e202eccd832f8c4b66a035c4cc`. On 2026-12-11 I downloaded the
two human-sourced question files in full and the first 4 MB of the article
file (473 of 6,221 articles).

- **Size and format.** 6,221 help articles, about 2.3M words (473 sampled
  articles average 368 words). Article bodies contain HTML.
- **The sample, under decision D4.** The 400 human-sourced questions cite
  340 distinct articles. Those, plus 1,000 others drawn with a fixed seed,
  make 1,340 articles and about **0.56M words** (estimate: cited articles in
  the slice average 576 words). The seed and the list of article IDs must
  be recorded with the test set.
- **Pinning.** The Hub commit above. The card gives "Snapshot date:
  **2024-12-02** (English-only)."

**Cleaning and what it teaches.** Moderate: HTML to text, keeping lists and
step numbers; near-duplicate articles for neighbouring products. The
sampled corpus has one built-in distortion to report with every score:
cited articles are 25% of it (340 of 1,340) against 5% of the full
knowledge base, so retrieval looks easier than it is.

**Example questions** (the first two are the dataset's).

1. *Single document.* "How can I restore some deleted products?" Answer: it
   is not possible; products can be hidden instead. One article cited.
2. *Several documents.* "I want to know if the Wix store function work for
   selling services instead of just physical goods". The answer contrasts
   Wix Stores with Wix Bookings and cites two articles.
3. *Unanswerable* (mine, **not checked**). How do I restore a deleted
   product from a recycle bin in the Wix mobile app? I read 473 of the
   6,221 articles, so I cannot say the knowledge base lacks this.

**Routes and the owner's minutes.**

| Route | Items | Basis |
|---|---|---|
| Existing question sets | 65 | 200 questions from support tickets with expert-written answers (52 cite two or three articles) and 200 distilled from support chats (27 cite two or three). 20 are fully checked as the gold core. |
| Unanswerable by construction | 10 | |

75 reviewed at 1 to 2 minutes: **75 to 150 minutes**.

**The multimodal next step.** In the slice, 285 of 473 articles contain
images (1,565 image tags) and 43 contain video or animation: screenshots of
the product's editor and dashboards. The image files are not in the
dataset; the articles point at Wix's content servers, and I did not read
the terms for fetching them. That, not the amount, keeps this at medium.

**Why an enterprise AI team would recognise it.** It is the commonest
enterprise deployment there is: a support assistant over a help centre,
measured on real tickets.

**Main risks.**

- The corpus is a sample, with the distortion described above.
- It is a snapshot from 2024-12-02 of a product that changes, and it has no
  versions to reason about.
- Real users' questions can carry personal details. One question in the
  chat-derived set includes a site's domain name. Check before publishing
  any item.
- The domain is a website builder, which the owner has no other reason to
  learn.

**Scores.**

1. *Vouch cheaply:* high. 75 to 150 minutes, all reviewed, real questions.
2. *Retrieval needed:* medium. A widely used product, so models know it in
   general; step-by-step detail as of the snapshot is less certain.
3. *Mirrors a customer:* medium. Real support questions and overlapping
   articles, but one source and one snapshot.
- *Multimodal:* medium. Many screenshots, hosted outside the dataset under
  terms not read.
4. *Enjoyable:* high. Anyone understands a help desk, and a wrong answer
   sends a customer the wrong way.
5. *Second project:* low.

## 3. Shortlist

By the owner's ranking rule the top three are ViDoRe V3 Industrial (the 2024
to 2025 manuals), ViDoRe V3 HR, and the AMI meetings with QMSum questions.
Round 1's shortlist (vLLM, Kubernetes, Docker) now sits at ranks 8 to 10
(its three paragraphs are in this file's history at commit `328cd25`; the
diagrams moved into the entries),
for one reason: none of the three has an existing question set, and the
first criterion ranks every candidate that has one above every candidate
that does not.

**My recommendation: ViDoRe V3, starting on the HR subset.** The rule puts
Industrial first, on the "enjoyable" criterion. I would start on HR for
three reasons that the low, medium, high scale hides. It is the
only one of the three ViDoRe subsets whose licence I could read at the
publisher's own site.
It fits the size gate whole, with no subset to defend. And it has the most
questions that need a chart or infographic (62, against 24 in the
Industrial subset), which is the property this round was run to find. The
three subsets share a schema, so code written for HR runs on Industrial
unchanged, and switching later costs a download.

What the owner must learn to use it: how a retrieval benchmark's relevance
labels work (`qrels`, graded relevance, why recall@k is computed per page
and not per chunk), and how machine-extracted PDF text goes wrong. Both are
standard terms worth knowing for the work the brief describes.

### 1. ViDoRe V3 Industrial, 2024 to 2025 manuals

It ranks first because it scores high on every criterion except the last:
human questions with marked pages, obscure and recently revised content, a
set of manuals with tables and diagrams, page images in the same release,
and a problem anyone understands. Its weaknesses are in the gates, not the
scores. It passes the size gate only as the 12 most recent manuals, and in
that subset no existing question spans two manuals, so cross-manual
questions have to be drafted. Its source documents carry a public-release
statement that I could read only as the dataset quotes it. The plan
assumes the owner accepts both. If the licence point matters, HR avoids it.

```mermaid
flowchart LR
  subgraph sub["Subset: 12 manuals dated 2024 or 2025, 930,491 words"]
    fs["TO 00-25-172 (2025)<br/>fuel servicing, 114 pages"]
    cl["TO 00-25-172CL-4 and CL-5 (2024)<br/>companion checklists"]
    veh["TO 36-1-191 (2024)<br/>vehicles, 383 pages"]
    oth["8 other manuals"]
  end
  old["Held out: 15 manuals dated 1999 to 2023<br/>including checklists CL-1 and CL-3"]
  q1["Question 119<br/>cites 5 pages of TO 36-1-191"]
  q2["Question 118<br/>cites pages 39 and 88 of TO 00-25-172"]
  img["Page images<br/>24 human questions need<br/>an infographic or image"]
  q1 --> veh
  q2 --> fs
  fs -. "same procedures,<br/>long form and checklist" .- cl
  fs -. "cross-manual questions<br/>exist only with these" .- old
  sub --> img
```

Solid arrows are page labels in the dataset. Dotted lines join documents
that cover the same ground, which is where drafted two-document questions
would come from. That the checklists restate the manual is my inference
from their identifiers and from questions that cite both.

### 2. ViDoRe V3 HR

It ranks second, level with Industrial on the first four criteria and
behind it only on "enjoyable": a wrong employment statistic costs less,
visibly, than a wrong maintenance step. It is the candidate with nothing
resting on an assumption. All 14 publications are marked CC BY 4.0 and the
European Commission's own notice says the same; the whole corpus is
592,857 words; 167 human questions are split almost evenly between text
(68), tables (37) and visuals (62), so the text-first project has 105
questions to draw on and the multimodal step has 62 waiting. One check
remains for the owner: the copyright notice inside each PDF, which the EU's
Publications Office asks reusers to read.

```mermaid
flowchart LR
  e25["Employment and Social Developments<br/>in Europe, later edition"]
  e24["Employment and Social Developments<br/>in Europe, 2024 edition"]
  jer["Joint Employment Report 2025"]
  mob["Annual Report on<br/>Intra-EU Labour Mobility"]
  dom["Access for domestic workers<br/>to labour and social protection"]
  oth["9 other publications"]
  q155["Question 155<br/>part-time work by gender"]
  q264["Question 264<br/>platforms for EU legislation"]
  q163["Question 163<br/>part-time rates, 2024<br/>chart and table"]
  q155 --> e25
  q155 --> e24
  q264 --> dom
  q264 --> mob
  q163 --> mob
  e25 -. "two editions:<br/>later one governs" .- e24
```

Arrows are page labels in the dataset. Question 155 is the useful kind: its
pages are in two editions of the same annual report.

### 3. AMI meetings with QMSum questions

It ties with ViDoRe V3 Finance on every criterion and takes third place on
choice 13: its licence is stated at the source and Finance's is not. It is
the most different of the shortlisted options. The corpus is speech, the
documents come in dated series so later ones supersede earlier ones, and
the next step is audio rather than page images. It is also the riskiest of
the three to evaluate. Reference answers are paraphrases, so the LLM judge
in the brief's plan carries more weight and the owner's 100 hand labels
will be harder to make. I would take it only if the owner wants the
evaluation problem to be the hard part.

```mermaid
flowchart LR
  subgraph series["One team's day: series ES2002"]
    a["ES2002a<br/>price 25 Euro<br/>production cost 12.50"]
    b["ES2002b<br/>market research,<br/>target age group"]
    c["ES2002c<br/>market trends,<br/>materials"]
    d["ES2002d<br/>design changes,<br/>costs checked against budget"]
    a --> b --> c --> d
  end
  more["Other series<br/>ES, IS and TS: 137 meetings"]
  aud["Recordings<br/>audio, video, slides, whiteboard"]
  a -. "cost set here" .- d
  series --- more
  series -. "same meetings" .-> aud
```

Arrows show time order within a series; the dotted line joins the two
meetings the several-document example needs.

### The next two distinct corpora

Because ranks 1, 2 and 4 are one benchmark, the owner may want the
shortlist read as three different corpora. After ViDoRe V3 and the AMI
meetings, the next is **WixQA, sampled** (rank 5): real support tickets,
the cheapest honest test set in the screen, held back by a sampled corpus,
a 2024 snapshot and screenshots that are not in the dataset. After it come
the Hugging Face courses (rank 6), which I would not choose: a model answers
most of their questions without retrieval.

### What the ranking rule does not show

- **The second project.** Every candidate in ranks 1 to 5 scores low on the
  fifth criterion. If the link to the second project matters more to the
  owner than the ranking order says, the choice is the **LLM serving
  stack** (rank 7): it is vLLM's documentation, round 1's first choice,
  joined to the four projects around it, which repairs vLLM's one-source
  weakness. It costs 155 to 310 owner minutes instead of 75 to 150, and its
  multimodal step is small.
- **Ready-made test sets cut both ways.** Ranks 1 to 6 are cheap because
  someone else wrote the questions. That removes the stage where the owner
  learns to write them, and published questions may be in models' training
  data. A gold core the owner fully checks, reported separately, answers
  the second point but not the first.
- **Three of the top four passes lean on a subset, an estimate or a
  statement I could not open at source.** Only HR does not.

### What to check first

1. Open three of the HR PDFs and read their copyright notices.
2. Download the HR dataset (442 MB) and read 20 human questions against
   their pages, timing the review. If it takes more than two minutes each,
   the first criterion's "high" is too generous for every ViDoRe subset.
3. Run a no-retrieval baseline on those 20. If a model answers most of
   them unaided, the second criterion is wrong and the documentation
   candidates look better.

## Verification of quoted clauses

Before finishing each round, every licence and terms URL quoted above was
fetched again and each quoted clause was searched for in the fetched text,
after removing HTML tags and collapsing whitespace (licence files wrap
lines; web pages wrap links in tags). The check after round 2 covered both
rounds: **124 checks of a quoted clause against its source, across 38
URLs; every clause found verbatim; none marked.** It ran on 2026-12-11 at
23:48 UTC.

Two quotations differ from one of their sources in typography only, each
noted where it appears:

- The ShareAlike sentence has a typographic apostrophe in the OWASP Cheat
  Sheet Series file and in the Creative Commons legal code, and a straight
  one in the other files.
- The ViDoRe V3 sentence about source documents sets the field name in
  code markup on the HR and Finance cards and not on the Industrial card.

The `license` values quoted for the three ViDoRe V3 subsets are fields in a
data file, not text on a page. I read them again from the
`documents_metadata` file of each dataset at its pinned commit; each
dataset has one value for all its documents, as quoted.

Two pages that a dataset cites for its documents' licence refused my
request with 403 and were not read: `sec.gov/about/privacy-information`
and `robins.af.mil/About-Us/Technical-Orders/`. Nothing is quoted from
them.

Facts not verified by re-fetching: word, file and image counts (measured
once, from the clones and dataset files named above), Stack Exchange API
counts (queried once), Hugging Face Hub search results (queried once), and
quotations from documentation files, which were read in the clones at the
commits given.
