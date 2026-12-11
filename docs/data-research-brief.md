# Research brief: candidate data for the QA project

You are running this research unattended. Nobody will be available to answer
questions while it runs; the owner reads the result afterwards. Where this
brief leaves a choice open, make it, and record the choice and the reason in
the output.

The owner settled every decision this brief depends on (2026-12-12). Do not
reopen them.

## Setup checks

1. **Agent kit.** The owner's working agreement should be in your context as
   `~/.claude/CLAUDE.md`, headed "Working agreement", installed from
   github.com/PeachDew/agent-kit by the environment's setup script. If it is
   absent, clone the kit, run `./install.sh claude --all-skills`, and read
   `AGENTS.md`. Follow it throughout.
2. **Network.** Fetch one public licence page (for example
   https://creativecommons.org/licenses/by/4.0/). If no page outside GitHub
   and package registries can be fetched, stop with end state "blocked:
   network access" and say so in the output. Do not fall back on memory for
   any licence.
3. **Branch.** Commit to the branch the session names and push it.

## The project this is for

A public portfolio project in applied AI engineering: a question answering
service over a document corpus, built from a single model call upward, with a
measurement at every stage. Planned stages: a test set of 50 to 100 questions
with reference answers and source passages; retrieval written by hand
(embeddings, BM25, hybrid) measured with recall@k and MRR; answers with
citations and an explicit refusal; an evaluation harness with an LLM judge
validated against the owner's hand labels on about 100 outputs; concurrency,
retries and latency measurement; tracing; CI that fails when scores regress.

The owner wants data they can start on almost immediately: ready to obtain,
clearly licensed for this use, and worth their time.

## The owner's settled answers

- **Domains to search.** Documentation for AI and ML engineering tools (model
  libraries, inference servers, LLM APIs and frameworks); documentation for
  general developer tooling (languages, containers, orchestration, CI, version
  control); and domains the owner does not know yet but would benefit from
  learning, provided the answers are stated in the text so they can be checked
  by reading. Exclude Singapore government and public-service information.
- **The work it should resemble:** an AI system built for an enterprise
  customer. Messy, multi-source documents, answers that must cite their
  source, and evaluation that would matter to the customer's users.
- **Modality:** text, including documents with tables. No images, audio or
  video.
- **The owner's time per test item:** 1 to 2 minutes to review a drafted
  question and answer against its source; 5 to 10 minutes to write one from
  scratch.
- **Collection tooling:** the repository's `corpus.py` crawler is used only if
  the chosen data must be fetched page by page. Prefer data that needs no
  crawler.

## Gates

Screen each candidate against these first. A candidate failing any gate is
dropped, with the failing gate recorded.

1. **The licence covers each use.** Quote a clause, with URL and date read,
   for each of four uses: automated retrieval; storing copies locally; sending
   the text to a third-party model or embedding API; publishing short excerpts
   (questions, reference answers, passage identifiers) in a public repository.
   A use the terms forbid fails the gate. A use the terms do not mention is
   recorded as "not addressed" and does not fail it.
2. **Ready to obtain.** A bulk download exists (an archive, a dataset release,
   or a documentation source repository that can be cloned), or a plain
   scripted request with an honest user agent succeeds. Record the command,
   the result and the date. Getting past any block, such as a CDN refusing
   scripts, is not allowed.
3. **Sized right:** roughly 100,000 to 1,000,000 words of text.
4. **Answers are checkable:** most questions have one correct answer stated in
   the text. Where documents conflict, a rule (date or version) decides which
   one is right.
5. **Questions can need several documents:** answering some questions requires
   combining passages from two or more documents.
6. **Not advice:** drop a corpus whose natural questions ask for personal
   medical, legal or financial advice.

Cleaning the data is not a gate. Some cleaning is acceptable when the work is
itself worth learning (for example, parsing tables out of HTML, resolving
duplicate pages across versions). Record how much cleaning a candidate needs
and what it would teach.

## Ranking

Score each passing candidate low, medium or high on each criterion, with a
reason. Rank by the first criterion, then break ties by the rest in order.

1. **The owner can vouch for the test set cheaply.** Count the owner's minutes
   for a 75-item test set using the times above and the routes below. A domain
   the owner knows lowers the time; so does a cheap route to ground truth. An
   LLM may help the owner understand an unfamiliar domain, but the source
   passage, not the model, decides whether an answer is right.
2. **Retrieval is needed.** If the facts are well known and old enough to be
   in current models' training data, a model answers without retrieval and the
   project shows little gain from it. Recent, obscure or frequently revised
   material scores high. Give publication or last-revision dates.
3. **It mirrors a customer's problem:** several sources, overlapping documents,
   versions that change, answers that must cite their source. Questions over
   AI research papers are the most common choice for a project like this and
   score low here.
4. **It is enjoyable to work on and explain:** the problem fits in one sentence
   to a non-specialist, and a wrong answer has a visible cost.
5. **It connects to the owner's second project,** which fine-tunes and serves
   a small model with PyTorch, vLLM and Kubernetes.

## Routes to an affordable test set

Reviewing an item costs the owner far less than writing one. For each passing
candidate, say which routes apply and how many of the 75 items each could
supply.

| Route | How it works | Main risk |
|---|---|---|
| Existing question sets | Published question and answer pairs with source passages for this corpus, under a licence that permits use | Models may have seen them in training; they may not fit the question types needed |
| Mined real questions | Real users' questions linked to the documents that answer them: FAQs, forum threads with an accepted answer citing a doc section, issue trackers | The forum content's licence; thread answers can be wrong or outdated |
| Generated from structure | Documents produced from, or paired with, structured data (API references, version histories, tables), so answers can be computed by code | Templated questions are narrow and easy to retrieve for |
| Drafted by a model, checked by the owner | A model drafts items from chosen passages, including passage pairs for multi-document questions; the owner accepts, edits or rejects each | Drafts copy the passage's wording, which flatters keyword retrieval |
| Gold core and silver bulk | The owner writes or fully checks 20 to 30 items; the rest come from cheaper routes; the gold items measure how often the cheaper ones are wrong | Two quality levels must be reported separately |
| Unanswerable by construction | Change one fact in an answerable question so the corpus no longer contains the answer | Some changed questions become nonsensical and need a quick check |

## Output

Write `docs/data-options.md`, in three parts:

1. **Screen:** one line per candidate screened, with its source and either
   "passed" or the gate it failed and why.
2. **Entries,** for passing candidates only:
   - a one-sentence pitch;
   - for each of the four licence uses: the clause quoted, URL, date read;
   - how to obtain it, its size and format, and how a fixed version is pinned
     (release tag, dated dump, commit hash), from a small sample you inspected;
   - cleaning needed, and what it would teach;
   - three example questions: one single-document, one needing several
     documents, one the corpus cannot answer;
   - the routes that apply, items per route, and the owner's minutes for 75
     items;
   - why an enterprise AI team would recognise the problem;
   - the main risk;
   - low, medium or high on each ranking criterion, with a reason.
3. **Shortlist:** the top three by the ranking rule, a paragraph each. If fewer
   than three candidates pass, say so; do not lower a gate.

### Presenting it for review

The owner reviews every decision in the output, so shape it for reviewing,
not only for reading:

- **Where structure is easier seen than read, draw it.** For example: the
  screen as a funnel from screened to passed to shortlisted; for each
  shortlisted corpus, how its documents link, so the multi-document
  questions are visible. Use Mermaid diagrams inside the Markdown, which
  GitHub renders.
- **Where the owner will compare or filter, make it interactive.** If this
  session can publish an artifact page, publish one beside the Markdown: a
  table of all screened candidates that can be sorted and filtered by gate
  result and by each score, with each row opening that candidate's entry.
  Commit the page's source as `docs/data-options.html`.
- **The Markdown is the record.** A diagram or page shows the same facts in a
  form that is quicker to check; it adds no claim the Markdown lacks. Where a
  plain table already answers the question, use the table.

**Stop** when five candidates have passed the gates or fifteen have been
screened, whichever comes first. End states: done, or blocked (say what
blocked it). Write no code beyond what a review page needs, download nothing
beyond small samples, and change no files except `docs/data-options.md` and
`docs/data-options.html`.

**Before finishing,** re-open every licence URL you quoted and confirm each
quoted clause appears in it verbatim. Mark any that do not. Every claim about
a licence or a dataset carries its source and the date you read it; a clause
you did not open during this run is not quoted.

Commit the output with a conventional commit message and push.
