# Handover: choose the data for the QA project

A transient brief for the next Claude Code session, which runs on the web and
has none of the conversation that produced this file.

Status: third draft, 2026-12-12. The criteria in "What the data must do" are
proposed and wait for the owner's confirmation.

## Setup

1. **Agent kit.** The web environment's setup script is meant to install the
   owner's agent kit (github.com/PeachDew/agent-kit). Its installer links the
   kit's `AGENTS.md` to `~/.claude/CLAUDE.md`, so in your context it appears as
   that file, headed "Working agreement". If it is absent, clone the kit, run
   `./install.sh claude --all-skills`, and read `AGENTS.md`. It applies to all
   work here.
2. **Skills from the kit that apply:** `refine-loop` (rules for work that runs
   with nobody watching), `grilling` (if the owner asks to be questioned on
   the plan), `conventional-commits` (every commit). `upgrade-mode` applies
   later, when the owner builds.
3. **Network access.** The research must open web pages. A cloud environment
   on the default Limited network level reaches package registries and GitHub
   only. Before designing the job, fetch one licence page as a test. If it
   fails, ask the owner to set the environment's network access to Full.
4. **Branch.** Push to the branch the session names. The cloud git proxy does
   not limit branches, but an earlier cloud session was told to push only to
   its `claude/...` branch.
5. **Stale README.** The README's Status, Scope, Sources and "Getting the
   data" sections describe the abandoned housing corpus. This file supersedes
   them until the new data is chosen.

## The project

A portfolio project in applied AI and ML engineering: a question answering
service over a document corpus, built from a single model call upward, where
every stage has a measurement. It is meant to demonstrate:

- an evaluation system built and validated by its author,
- retrieval measured against a test set,
- latency, cost and reliability measured before and after each change,
- all of it as public code.

Build order:

1. Test set: 50 to 100 questions, each with a reference answer and the
   passages that contain it, split into dev and held-out. Must include
   questions that need several documents and questions the corpus cannot
   answer. The owner is accountable for every item being correct; how the
   items are produced is open (see "Keeping the test set affordable").
2. A single direct model call with token and cost accounting.
3. Retrieval written by hand: chunking, embeddings, keyword baseline (BM25),
   hybrid. Measured with recall@k and MRR.
4. Answers with citations and an explicit refusal outcome.
5. Evaluation harness: deterministic checks, then an LLM judge validated
   against the owner's hand labels on about 100 outputs (confusion matrix,
   Cohen's kappa), tuned on dev and reported on held-out.
6. Concurrency, timeouts and retries, with p50 and p95 latency before and after.
7. OpenTelemetry tracing with tokens, cost and latency per stage.
8. Container, tests, and a CI job that fails when evaluation scores regress.

Ownership rule: the owner writes everything an interviewer could ask about.
Agents explain, review and look things up; they do not write that code.
Boilerplate (Dockerfiles, CI configuration) may be generated.

## What happened so far

- **First choice of data:** rules for buying a first home in Singapore, from
  four government agencies (HDB, CPF Board, IRAS, MAS). Chosen because
  answers are exact and checkable, questions cross agencies, some questions
  have no answer in the sources, and the rules change.
- **`corpus.py`:** a crawler that builds a committed per-URL record
  (`data/sources.csv`: how each page was found, when, a hash) while page
  contents stay local and ignored by git. It reads sitemaps, follows in-scope
  links, obeys robots.txt, and paces requests. Scope per host is in
  `data/hosts.toml`. It is not tied to housing and can serve a new corpus.
- **Why the choice failed:** HDB's CDN answers scripted requests with HTTP 403,
  and its terms of use (https://www.hdb.gov.sg, "Terms of Use", read
  2026-12-04) forbid copying the site's materials "for commercial or any other
  purpose" and caching the site without prior written permission. CPF's terms
  (https://www.cpf.gov.sg/member/terms-of-use, read 2026-12-04) permit one
  personal, non-commercial copy but also state that "caching and links to,
  and the framing of this Website or any of the Contents are prohibited". The
  owner chose to change the data rather than seek permission.
- **Lesson:** the licence was checked after the data was chosen, and the
  check asked one question where several uses were involved. The gate below
  comes first and covers each use separately.

## The next task: find candidate data

The owner wants a shortlist of data and problem spaces to choose from.

**How the work runs.** This session settles the open questions and the
criteria with the owner, then writes the job's brief to
`docs/data-research-brief.md`, with the owner's answers folded in, and gets
the owner's approval. The job reads that brief only; it does not read this
file. Once the brief is committed, this session deletes `HANDOVER.md`. The
job writes only `docs/data-options.md`.

### What the data must do (proposed)

The owner's starting premise: the problem space should matter to frontier AI
labs and big-tech applied AI teams, and be exciting to work on and to explain.
Refined below.

**Gates.** Each candidate is screened against these first. A candidate failing
any gate is dropped, with the failing gate recorded.

1. **Licence covers each use.** Quote a clause, with URL and date read, for
   each of four uses: automated retrieval; storing copies locally; sending the
   text to a third-party model or embedding API; publishing short excerpts
   (questions, reference answers, passage identifiers) in a public repository.
   A use the terms forbid fails the gate. A use the terms do not mention is
   recorded as "not addressed". Openly licensed text (Creative Commons,
   Apache, MIT, public domain, open-data licences) usually covers all four.
2. **Answers are checkable:** most questions have one correct answer stated in
   the text. Where documents conflict, a rule (date or version) decides which
   one is right.
3. **Questions can need several documents:** answering some questions requires
   combining passages from two or more documents.
4. **Obtainable and sized right:** roughly 100,000 to 1,000,000 words of text.
   Obtainable means a bulk download exists, or a plain scripted request with an
   honest user agent succeeds. Record the command, the status and the date.
   Getting past a block such as a CDN refusing scripts is not allowed.
5. **Not advice.** Reference, technical and regulatory text is fine. Drop a
   corpus whose natural questions ask for personal medical, legal or financial
   advice.

**Scored criteria.** Each scored low, medium or high, with a reason. Rank by
the first criterion, then break ties by the rest in order.

1. **The owner can vouch for the test set cheaply.** Step 1 needs 50 to 100
   correct items and step 5 needs about 100 outputs labelled by hand. A
   domain the owner knows well enough to judge answers quickly scores high,
   and so does one with a cheap route to ground truth (next section).
2. **Retrieval is needed.** If the facts are well known and old enough to be
   in current models' training data, a model answers without retrieval and
   steps 3 to 5 show little gain. Recent, obscure, or frequently revised
   facts score high. Give publication or last-revision dates.
3. **It mirrors a problem AI teams' customers bring.** These teams assess the
   engineering: evaluation, retrieval quality, failure analysis. The domain is
   the setting, and it should resemble what their customers deploy: several
   sources, overlapping documents, versions that change, answers that must
   cite their source. Questions over AI research papers are the most common
   choice for a project like this and add little.
4. **It is enjoyable to work on and explain:** the problem fits in one sentence
   to a non-specialist, and a wrong answer has a visible cost.
5. **It connects to the owner's second project** (fine-tuning and serving a
   small model with PyTorch, vLLM and Kubernetes).

### Keeping the test set affordable

The owner's time is the scarce input. Reviewing an item takes far less time
than writing one, so the routes below move the owner from author to reviewer.
They can be combined. For each candidate that passes the gates, the research
says which apply.

| Route | How it works | Main risk |
|---|---|---|
| Existing question sets | The corpus already has published question and answer pairs with source passages (a research benchmark or a vendor's evaluation set) under a licence that permits use | Models may have seen them in training, which inflates scores; the questions may not fit the project's question types |
| Mined real questions | Real users' questions linked to the documents that answer them: FAQ pages, forum threads with an accepted answer citing a doc section, issue trackers | Licence of the forum content; answers in threads can be wrong or outdated |
| Generated from structure | Documents produced from, or paired with, structured data (tables, version histories, API references), so answers can be computed by code and questions filled from templates | Templated questions are narrow and easy to retrieve for |
| Drafted by a model, checked by the owner | A model drafts items from chosen passages, including pairs of passages for multi-document questions; the owner accepts, edits or rejects each | Drafts copy the passage's wording, which makes keyword retrieval look better than it is; mostly easy questions unless asked otherwise |
| Gold core and silver bulk | The owner writes or fully checks 20 to 30 items; the rest come from cheaper routes; the gold items measure how often the cheaper items are wrong | Two quality levels must be reported separately |
| Unanswerable by construction | Take answerable items and change one fact so the corpus no longer contains the answer, or ask about something the corpus deliberately leaves out | Changed questions can become nonsensical; each needs a quick check |

### What the research produces

`docs/data-options.md`, in three parts:

1. **Screen:** one line per candidate screened, with its source and either
   "passed" or the gate it failed and why.
2. **Entries,** for candidates that passed only:
   - a one-sentence pitch;
   - for each of the four licence uses: the clause quoted, URL, date read;
   - size, format, and how a fixed version is obtained (release tag, dated
     dump, commit hash), from a small sample actually inspected;
   - three example questions: one single-document, one needing several
     documents, one the corpus cannot answer;
   - the routes from "Keeping the test set affordable" that apply, with the
     number of items each could supply toward a 75-item set;
   - why an applied AI team would recognise the problem;
   - the main risk;
   - low, medium or high on each scored criterion, with a reason.
3. **Shortlist:** the top three by the ranking rule, a paragraph each. Fewer
   than three passing candidates is a valid result; say so rather than
   lowering a gate.

**Stop** when five candidates have passed the gates or fifteen have been
screened, whichever comes first. End states: done, or blocked (say what
blocked it). No code, no downloads beyond small samples, no files outside
`docs/data-options.md`.

**The one check:** before finishing, re-open every licence URL quoted and
confirm each quoted clause appears in it verbatim. Mark any that do not.

### Designing the unattended run

- **State the situation, not a duration.** The owner's concern is that a
  stated time span invites work that fills it; the stop rule above bounds the
  work instead. It may still help to say that nobody will be watching. In one
  coding task in the kit's own runs (`docs/steering.md`, pattern 1, six
  attempts per prompt), the prompt that said so led agents to build checks
  that could fail. That prompt also differed in other ways, so the cause is an
  inference.
- **No loop.** Research has no check that can grade it, so `refine-loop` calls
  for one careful pass, not rounds of self-revision. Its other rule holds:
  the brief is written down and approved before the run starts.
- **Every claim about a licence or a dataset carries its source and date.**
  A clause not opened during the run is not quoted.

## Open questions for the owner

Settle these before writing the job's brief:

1. Which domains do you know well enough to judge 50 to 100 questions
   quickly? The research should include them.
2. Roughly how many minutes does it take you to review one drafted item, and
   to write one from scratch? The research uses these to compare routes.
3. Which kind of AI work should the project resemble most: customer-facing
   deployment of AI systems, open-source reference architectures for
   enterprises, or content understanding and labelling at scale? Each pulls
   scored criterion 3 a different way.
4. Keep this repository and rename it, or start a new one for the new data?
5. Keep `corpus.py` as the collection tool for the new corpus?
6. Text only, or should a multimodal corpus (images, tables, audio) be
   considered?
