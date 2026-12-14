---

slug: "intelligence-requirements-and-collection-management"
title: "Intelligence Requirements and Collection Management"
subtitle: "Intelligence & Analytical Tradecraft Compendium"
route: "/intelligence-osint/intelligence-requirements-and-collection-management/"
format: "Intelligence & OSINT"
subjects:
  - "Intelligence & OSINT"
date: "2026-10-01"
date_display: "2026"
status_label: "Analytical tradecraft reference"
release_status: "private-preview-addition"
authors:
  - "Mohnish Shende"
orcid: "0009-0000-9466-3056"
doi: ""
ssrn: ""
license: "All rights reserved"
pdf_url: ""
pdf_sha256: ""
source_type: "markdown"
source_path: "Intelligence Requirements and Collection Management.md"
source_sha256: "a42d06a66435c0fd9da768348627469dd720c88c434c0b553345a6729518d8cb"
word_count: 556
summary: "Reference guide detailing the intelligence cycle from priority intelligence requirements (PIRs) through collection tasking, gap tracking, and feedback."
related:
  - "/intelligence-osint/analysis-of-competing-hypotheses/"
  - "/intelligence-osint/osint-tradecraft/"
personal_contact_substituted: false
editorial_notes: "Converted directly from Obsidian Vault/Skills/Intelligence Requirements and Collection Management.md (SHA-256 a42d06a66435)."
is_flagship: false
---
**Sources:** UK MOD, JDP 2-00 *Intelligence, Counter-intelligence and Security Support to Joint Operations* (2023); NATO AJP-2.1 *Intelligence Procedures*; US Army, ATP 2-33.4 *Intelligence Analysis* (2020); ATP 2-22.9 *Open-Source Intelligence*.

## Use when

- Turning a decision-maker's problem into answerable information requirements.
- Building, prioritising, or auditing a collection plan.
- Diagnosing why a requirement has gone unanswered for weeks.
- Deciding whether a gap is a collection failure or an analysis failure.

## Operating principle

Requirements drive collection, collection drives analysis, analysis re-drives requirements. The cycle breaks in one of two places: a requirement nobody can answer, or collection nobody asked for. Most persistent intelligence gaps are one of those two.

## 1. The cycle, used as a checklist

1. **Direction.** Identify the decision, the requirement, and the priority. A requirement without a decision attached is curiosity.
2. **Collection.** Task assets against the requirement, with a deadline and a stated acceptable answer.
3. **Processing.** Convert raw material into usable form, and evaluate it as you do.
4. **Dissemination.** Deliver to the consumer who can act, in time to act.
5. **Assessment.** Judge whether the answer met the requirement, then re-task. This step is skipped most often and costs the most.

## 2. Writing a usable requirement

1. State the decision it supports. If no decision depends on it, cut it or demote it.
2. Bound it: actor, activity, place, and time window. "Understand the threat" is not a requirement.
3. State the standard of proof. What level of confidence will trigger action?
4. State the deadline, driven by the decision, not by the reporting schedule.
5. State what would count as an answer, including a negative answer. Otherwise collectors cannot recognise success.

## 3. Priority

1. Rank by decision impact, not by how interesting the subject is.
2. Identify the one or two requirements whose failure would invalidate the plan, and protect collection against them first.
3. Explicitly park lower priorities. An unparked low priority silently consumes high-priority capacity.
4. Re-rank when the decision timeline changes. Static priority lists are the most common cause of late, useless reporting.

## 4. Collection plan content

1. Requirement and priority, in the consumer's terms.
2. Candidate sources and disciplines, with the reason each can answer this specific question.
3. Indicators: what the answer would look like from each source.
4. Coverage gaps and single-point dependencies, named.
5. Review date and the trigger for re-tasking.

## 5. Diagnosing a gap

1. **Unanswerable requirement.** No source has access. Rewrite the requirement into something observable.
2. **Accessible but untasked.** Collection capacity exists and was pointed elsewhere. This is a management failure, not an intelligence failure.
3. **Tasked but not reported.** The collector found nothing. Distinguish nothing-exists from nothing-looked-for.
4. **Reported but not used.** Analysis did not consume it. Check dissemination paths and format before blaming collection.
5. **Used but not believed.** The source evaluation is the problem, not the coverage. See the source evaluation skill.

## 6. Assessment discipline

Judge collection against the requirement as written, not against how useful the material turned out to be. Record what was asked, what arrived, what did not, and what the gap now implies for the next cycle. Feed that judgement back into the next requirement set rather than into a lessons-learned annex nobody reads.
