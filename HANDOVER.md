# Handover: choose the data for the QA project

A transient brief for the next Claude Code session, which runs on the web.
Delete this file once its work is done; the record stays in git history.

Status: first draft, 2026-12-11. The criteria in "What the data must do" are
proposed and wait for the owner's confirmation.

## Setup

1. Start the web session with this repository only. Its `SessionStart` hook
   (`.claude/hooks/session-start.sh`) then installs the owner's agent kit
   (github.com/PeachDew/agent-kit, public) and prints its working agreement,
   `AGENTS.md`, into your context. A session with several repositories loads
   no repository's hooks. If the agreement is missing, follow `CLAUDE.md`.
2. Skills from the kit that apply to this work: `refine-loop` (rules for work
   that runs with nobody watching), `grilling` (if the owner asks to be
   questioned on the plan), `conventional-commits` (every commit).
   `upgrade-mode` applies later, when the owner builds.
3. Push to the branch the session names. The cloud git proxy does not limit
   branches, but an earlier cloud session was told to push only to its
   `claude/...` branch.

## The project

A portfolio project for applied AI and ML engineering roles: a question
answering service over a document corpus, built from a single model call
upward, where every stage has a measurement. The owner wants public evidence
of four things that recent job postings ask for and their record lacks:

- an evaluation system they built and validated themselves,
- retrieval measured against a test set,
- latency, cost and reliability measured before and after each change,
- public code.

Build order, fixed:

1. Test set: 50 to 100 questions written by hand, each with a reference answer
   and the passages that contain it, split into dev and held-out. Must include
   questions that need several documents and questions the corpus cannot
   answer.
2. A single direct model call with token and cost accounting.
3. Retrieval written by hand: chunking, embeddings, keyword baseline (BM25),
   hybrid. Measured with recall@k and MRR.
4. Answers with citations and an explicit refusal outcome.
5. Evaluation harness: deterministic checks, then an LLM judge validated
   against the owner's hand labels (confusion matrix, Cohen's kappa), tuned on
   dev and reported on held-out.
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
- **Why the choice failed:** HDB is the core source. Its CDN answers scripted
  requests with HTTP 403, and its terms of use forbid copying or caching any
  part of the site "for commercial or any other purpose" without prior
  written permission. CPF's terms, by contrast, permit copying for personal,
  non-commercial use. The owner chose to change the data rather than ask HDB
  for permission.
- **Lesson:** the licence was checked after the data was chosen. It has to be
  a gate before a candidate is recommended.

## The next task: find candidate data

The owner wants a shortlist of data and problem spaces to choose from. This
session designs that research with the owner, then runs it as a job with
nobody watching.

### What the data must do (proposed)

The owner's starting premise: the problem space should matter to frontier AI
labs and big-tech applied AI teams, and be exciting to work on and to explain.
Refined:

**Gates.** A candidate failing any of these is dropped:

1. **Licence permits local copies** for a personal, non-commercial project.
   Quote the clause and give its URL and the date read. Openly licensed text
   (Creative Commons, Apache, MIT, public domain, open-data licences) passes
   most easily.
2. **Answers are checkable:** most questions have one correct answer stated in
   the text, so a hand-written reference answer can be judged right or wrong.
3. **Some questions need several documents, and some have no answer** in the
   corpus.
4. **Obtainable and sized right:** roughly 150 to 1,000 documents of text,
   retrievable without getting past any access control.

**Scored criteria:**

- **The owner can write the test set.** Step 1 needs 50 to 100 questions with
  correct reference answers, written by hand. A domain the owner knows, or can
  learn quickly enough to judge answers, scores high. This outweighs every
  other criterion.
- **It mirrors a problem AI teams' customers bring.** What these teams assess
  is the engineering: evaluation, retrieval quality, failure analysis. The
  domain matters as the setting. It should resemble what their customers
  deploy: several sources, documents that overlap or contradict each other,
  versions that change, answers that must cite their source. A domain about
  AI itself (questions over AI papers) is the most common portfolio choice
  and stands out least.
- **It is enjoyable to work on and explain:** the problem fits in one
  sentence to a non-specialist, and a wrong answer has a visible cost.
- **It connects to the owner's second project** (fine-tuning and serving a
  small model with PyTorch, vLLM and Kubernetes). Shared ground is a bonus,
  not a requirement.

**Avoid:** domains where a confident wrong answer could cause harm (medical,
legal or financial advice) unless refusal is the point being measured, and
corpora that are only loosely structured opinion, where answers cannot be
judged.

### What the research produces

One file, `docs/data-options.md`, committed. For each candidate:

- a one-sentence pitch;
- source, licence clause quoted, URL and date read;
- size and format, from a small sample actually inspected;
- three example questions: one single-document, one needing several
  documents, one the corpus cannot answer;
- why an applied AI team would recognise the problem;
- the main risk;
- a score against each criterion above, with a reason.

Then a ranked shortlist of three with a paragraph each on why. No code, no
corpus downloads beyond small samples, nothing outside `docs/`.

### Designing the unattended run

- **State the situation, not a duration.** The owner's concern is that a
  stated time span invites work that fills it. A fixed deliverable and stop
  condition bound the work instead. Saying that nobody will be watching is
  still useful: in the kit's own runs that one fact made agents build checks
  they could not otherwise rely on (`docs/steering.md` in the kit, pattern 1).
- **A count and a stop condition:** for example, at least eight candidates
  assessed, at most fifteen, then stop. Name the end states: done, blocked
  (say what blocked it), or budget spent.
- **No loop.** Research has no check that can be run, so `refine-loop` calls
  for one careful pass, not rounds of self-revision. Its other rule holds:
  write the brief down and get the owner's approval before the run starts.
- **Every claim about a licence or a dataset carries its source and date.**

## Open questions for the owner

Settle these before the run:

1. Which domains do you know well enough to write and judge 50 to 100
   questions? The research should start from these, or at least include them.
2. Which kind of role should the project speak to most: customer-facing
   deployment of AI systems, open-source reference architectures for
   enterprises, or content understanding and labelling at scale? Each pulls
   the "mirrors a customer problem" criterion a different way.
3. Keep this repository and rename it, or start a new one for the new data?
4. Keep `corpus.py` as the collection tool for the new corpus?
5. Text only, or should a multimodal corpus (images, tables, audio) be
   considered?
