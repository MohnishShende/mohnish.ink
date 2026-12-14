---

slug: "analysis-of-competing-hypotheses"
title: "Analysis of Competing Hypotheses"
subtitle: ""
route: "/intelligence-osint/analysis-of-competing-hypotheses/"
format: "Intelligence & OSINT"
subjects:
  - "Intelligence & OSINT"
date: "2026-10-01"
date_display: "2026"
status_label: "Analytical tradecraft reference"
release_status: "live-approved-baseline"
authors:
  - "Mohnish Shende"
orcid: "0009-0000-9466-3056"
doi: ""
ssrn: ""
license: "All rights reserved"
pdf_url: ""
pdf_sha256: ""
source_type: "jekyll-markdown"
source_path: "_research/intelligence-osint/analysis-of-competing-hypotheses.md"
source_sha256: "fa176fc59c2df6361caf94fb39eb3a6eb8e144abe25e134dbf1332030fa4f4fd"
word_count: 2640
summary: "Structured Analysis of Competing Hypotheses (ACH) reference guide grounded in Richards J. Heuer Jr.'s methodology for evaluating evidence, mitigating confirmation bias, and ranking competing explanations."
related:
  - "/intelligence-osint/structured-analytic-techniques/"
  - "/investigative-research/ach-espionage-source-layer/"
personal_contact_substituted: false
editorial_notes: "Preserved canonical route and curated text; stripped Jekyll wrapper tags and normalized headings."
is_flagship: false
---
<aside class="editorial-note">Author’s working synthesis of open-source analytical tradecraft; not an official or current policy manual.</aside>

Structured Analysis of Competing Hypotheses (ACH) for judgment under uncertainty, competing explanations, deception risk, technology-lineage analysis, intelligence questions, and bias-resistant research. Use when evidence is incomplete, ambiguous, contradictory, or multiple plausible explanations must be compared.

------------------------------------------------------------------------

### Operating principle

Use ACH when an analytical problem has **multiple plausible explanations** and the danger is that you will seize on the first explanation that feels coherent.

ACH is not a way to prove your preferred hypothesis. It is a way to make hypotheses compete, then ask which ones survive the evidence best.

> The most likely hypothesis is usually the one with the least evidence against it, not the one with the most evidence for it.

### Why this skill exists

Heuer’s central warning is that intelligence analysis is a mental process conducted under incomplete, ambiguous, and often contradictory information. Analysts naturally construct mental models, then interpret new information through those models.

This creates recurring risks:

- seeing what we expect to see;

<!-- -->

- assimilating new information into existing images;

<!-- -->

- becoming more confident as more information accumulates, without becoming more accurate;

<!-- -->

- selecting the first “good enough” explanation;

<!-- -->

- favoring confirming evidence;

<!-- -->

- ignoring absent evidence;

<!-- -->

- over-reading coherence, causality, and intention;

<!-- -->

- treating hindsight as if it had been foresight.

ACH is a discipline for slowing that process down.

------------------------------------------------------------------------

## 1. When to use ACH

Use ACH when:

- there are several plausible explanations or outcomes;

<!-- -->

- the evidence is incomplete, ambiguous, or contradictory;

<!-- -->

- a preferred interpretation is starting to feel “obvious”;

<!-- -->

- deception, denial, signaling, propaganda, or concealment is possible;

<!-- -->

- the stakes of being wrong are high;

<!-- -->

- you need an audit trail for how a judgment was reached;

<!-- -->

- you are working with cases that may fit an emerging pattern;

<!-- -->

- you are tempted to say “there is no evidence that…”;

<!-- -->

- you need to distinguish hypothesis-generation from hypothesis-confirmation.

Do not use full ACH when:

- the question is a simple factual lookup;

<!-- -->

- only one explanation is genuinely plausible;

<!-- -->

- the evidence base is too thin to discriminate among hypotheses;

<!-- -->

- the task is exploratory note-taking rather than judgment.

Use a lightweight ACH instead when speed matters.

------------------------------------------------------------------------

## 2. Core cognitive warnings from Heuer

### 2.1 Perception is active, not passive

People do not simply record reality. They construct it. What an analyst perceives is shaped by past experience, training, cultural assumptions, organizational norms, and expectations.

**Rule:** If a fact fits your existing model, it will be easy to see. If it contradicts the model, it may be ignored, distorted, or explained away.

### 2.2 We tend to perceive what we expect

Unexpected phenomena require more information, and more unambiguous information, before they are recognized.

**Implication:** If an event would surprise you, you need to ask what indicators you would actually expect to see before it happens.

### 2.3 Mind-sets form quickly and resist change

Once an analyst forms an image, later information tends to be assimilated into that image.

**Implication:** Early judgments are dangerous. They become anchors.

### 2.4 Incremental information can hide cumulative change

If information arrives one piece at a time, no single report may be enough to force a change in judgment. The cumulative pattern may be missed.

**Countermeasure:** Periodically re-examine the whole evidence base from the ground up.

### 2.5 More information does not necessarily improve accuracy

Heuer emphasizes research showing that once an experienced analyst has the minimum information needed for an informed judgment, additional information often increases confidence more than accuracy.

**Implication:** Do not ask only “do I need more information?” Ask “do I need better discriminating information?”

### 2.6 Analysis requires externalization

Working memory is limited. Complex problems must be decomposed and externalized.

**Rule:** If the issue is complex, get it out of your head and into a table, matrix, list, diagram, or model.

### 2.7 Disconfirmation is stronger than confirmation

A hypothesis can be consistent with a large body of evidence and still be wrong, because the same evidence may also fit other hypotheses.

**Rule:** Seek evidence that would make a hypothesis unlikely, not evidence that merely supports it.

------------------------------------------------------------------------

## 3. The ACH workflow

### Step 1 — Identify possible hypotheses

Generate all plausible hypotheses before evaluating any of them.

Use brainstorming, outside perspectives, hostile review, or role-switching. Do not begin with the favored explanation.

Good hypothesis sets include:

- the favored hypothesis;

<!-- -->

- a normal-development or null hypothesis;

<!-- -->

- a selection-bias or coincidence hypothesis;

<!-- -->

- a deception or concealment hypothesis if relevant;

<!-- -->

- a mixed-mechanism hypothesis when cases may not share one pathway.

#### Important distinction

Do not reject a hypothesis merely because it is **unproven**.

Reject it only when it is **disproved** or made unlikely by diagnostic evidence.

This is especially important for deception. If deception is well executed, you should not expect obvious evidence of it.

------------------------------------------------------------------------

### Step 2 — List evidence and arguments

List evidence broadly. Include:

- direct evidence;

<!-- -->

- absence of expected evidence;

<!-- -->

- source claims;

<!-- -->

- technical facts;

<!-- -->

- historical analogies;

<!-- -->

- assumptions;

<!-- -->

- logical deductions;

<!-- -->

- anomalies;

<!-- -->

- contrary indicators;

<!-- -->

- source reliability concerns.

Separate evidence from assumptions.

#### Evidence example

> The Venus 175 tooling and rights were reportedly sold to Tianjin Watch Factory.

#### Assumption example

> A foreign-origin production base implies a broader state technology absorption pattern.

Assumptions must be entered into the matrix because they often drive the final judgment.

------------------------------------------------------------------------

### Step 3 — Build the ACH matrix

Create a matrix with hypotheses across the top and evidence down the side.

Then evaluate each item of evidence against each hypothesis.

Use simple notation:

| Code | Meaning                                   |
|------|-------------------------------------------|
| C    | Consistent with hypothesis                |
| I    | Inconsistent with hypothesis              |
| N    | Neutral / not applicable / not diagnostic |
| ?    | Unknown or unclear                        |

Optional additions:

| Code | Meaning                         |
|------|---------------------------------|
| CC   | Strongly consistent             |
| II   | Strongly inconsistent           |
| D    | Deception-sensitive             |
| R    | Reliability concern             |
| A    | Assumption rather than evidence |

#### ACH matrix template

| Evidence / argument | H1  | H2  | H3  | Notes                  |
|---------------------|-----|-----|-----|------------------------|
| E1                  | C   | C   | N   | Low diagnostic value   |
| E2                  | I   | C   | C   | Weakens H1             |
| E3                  | C   | I   | N   | Diagnostic if reliable |

Work **across the rows first**. Ask: how does this one item of evidence relate to each hypothesis?

Do not work down one hypothesis at a time yet. That invites confirmation bias.

------------------------------------------------------------------------

### Step 4 — Identify diagnostic evidence

Evidence is diagnostic if it helps distinguish among hypotheses.

Low diagnostic evidence:

> China produced an advanced system.

This may fit many hypotheses.

High diagnostic evidence:

> A specific foreign design, tooling package, production line, source code base, engineering team, or subsystem can be traced into the later domestic system.

That discriminates more strongly.

#### Diagnosticity rule

Evidence that is consistent with every hypothesis is not very useful, even if it feels supportive.

The key question is:

> Which evidence is hard for one hypothesis to explain but easy for another?

------------------------------------------------------------------------

### Step 5 — Refine hypotheses and evidence

After building the first matrix:

- merge hypotheses that the evidence cannot distinguish;

<!-- -->

- split hypotheses that are too broad;

<!-- -->

- remove evidence with no diagnostic value;

<!-- -->

- add missing assumptions;

<!-- -->

- add absent evidence that should exist if a hypothesis were true;

<!-- -->

- mark evidence that may be unreliable, manipulated, or ambiguous.

Keep removed evidence in a separate section called “considered but non-diagnostic.”

------------------------------------------------------------------------

### Step 6 — Draw tentative conclusions by eliminating hypotheses

Now work **down the columns**.

For each hypothesis, ask:

- What evidence is inconsistent with this hypothesis?

<!-- -->

- How serious is the inconsistency?

<!-- -->

- Is the inconsistency based on reliable evidence?

<!-- -->

- Can the hypothesis explain the absence of expected evidence?

<!-- -->

- Is the hypothesis surviving because it is strong, or because it is vague?

#### Heuer’s rule of thumb

The hypothesis with the fewest serious inconsistencies is often the strongest survivor.

Do not simply count pluses. Pluses are cheap. Minuses matter more.

------------------------------------------------------------------------

### Step 7 — Test sensitivity

Identify the few linchpin items that drive the judgment.

For each linchpin, ask:

- What if this evidence is wrong?

<!-- -->

- What if the source is unreliable?

<!-- -->

- What if this is deception?

<!-- -->

- What if the evidence has another interpretation?

<!-- -->

- What assumption am I smuggling in?

<!-- -->

- Would the conclusion change if this item were removed?

If the conclusion depends on one or two fragile items, confidence should be low or moderate, not high.

------------------------------------------------------------------------

### Step 8 — Report all serious hypotheses

Do not report only the preferred hypothesis.

A good ACH judgment includes:

1.  the most likely hypothesis;

<!-- -->

1.  the alternatives considered;

<!-- -->

1.  why alternatives were rejected or weakened;

<!-- -->

1.  the evidence that mattered most;

<!-- -->

1.  the assumptions that mattered most;

<!-- -->

1.  confidence level;

<!-- -->

1.  what would change the assessment.

#### Recommended language

Use:

- “most consistent with the evidence”;

<!-- -->

- “least inconsistent with the evidence”;

<!-- -->

- “supports but does not prove”;

<!-- -->

- “does not distinguish between H1 and H2”;

<!-- -->

- “requires lineage evidence”;

<!-- -->

- “hypothesis-generating, not doctrine-confirming.”

Avoid:

- “proves”;

<!-- -->

- “obviously”;

<!-- -->

- “clearly shows”;

<!-- -->

- “there is no evidence that…” unless you have asked whether evidence should be observable.

------------------------------------------------------------------------

### Step 9 — Define indicators for future collection

ACH is not finished when the judgment is written.

List future indicators that would:

- strengthen the leading hypothesis;

<!-- -->

- weaken it;

<!-- -->

- revive a rejected hypothesis;

<!-- -->

- suggest deception;

<!-- -->

- indicate that events are taking a different course.

#### Indicator template

| Indicator | Would strengthen | Would weaken | Collection target |
|----|----|----|----|
| \[future observation\] | H1 | H2 | \[source / query / archive / technical test\] |

------------------------------------------------------------------------

## 4. Minimal ACH version

Use when time is short.

### Quick ACH checklist

1.  What is the question?

<!-- -->

1.  What are at least three plausible hypotheses?

<!-- -->

1.  What evidence would disprove each one?

<!-- -->

1.  What evidence fits all hypotheses and is therefore not diagnostic?

<!-- -->

1.  What assumption is doing the most work?

<!-- -->

1.  What evidence is missing but should exist?

<!-- -->

1.  What would change my mind?

<!-- -->

1.  What confidence level is justified?

------------------------------------------------------------------------

## 5. Full ACH output template

### Analytical question

\[State the question narrowly.\]

### Hypotheses

- **H1:** \[Main hypothesis\]

<!-- -->

- **H2:** \[Alternative explanation\]

<!-- -->

- **H3:** \[Selection bias / coincidence / null explanation\]

<!-- -->

- **H4:** \[Mixed or deception hypothesis, if relevant\]

### Evidence and assumptions

| ID  | Evidence / assumption | Source            | Reliability  | Notes       |
|-----|-----------------------|-------------------|--------------|-------------|
| E1  | \[Evidence\]          | \[Source\]        | High/Med/Low | \[Comment\] |
| A1  | \[Assumption\]        | Analyst inference | N/A          | \[Comment\] |

### ACH matrix

| Evidence / argument | H1  | H2  | H3  | H4  | Diagnosticity | Notes                       |
|---------------------|-----|-----|-----|-----|---------------|-----------------------------|
| E1                  | C   | C   | N   | ?   | Low           | Fits several hypotheses     |
| E2                  | C   | I   | N   | C   | High          | Distinguishes H1/H4 from H2 |
| A1                  | C   | ?   | ?   | C   | Medium        | Assumption; test separately |

### Diagnostic evidence

- \[Evidence that most strongly distinguishes hypotheses\]

<!-- -->

- \[Evidence that weakens the favored hypothesis\]

<!-- -->

- \[Evidence that remains ambiguous\]

### Sensitivity analysis

| Linchpin                    | If wrong, effect on judgment | Confidence impact |
|-----------------------------|------------------------------|-------------------|
| \[Key evidence/assumption\] | \[Effect\]                   | \[Low/Med/High\]  |

### Assessment

**Most likely hypothesis:** \[H#\]

**Confidence:** Low / Moderate / High

**Reasoning:** \[Explain why this hypothesis survives better than the alternatives.\]

### Alternatives rejected or weakened

- **H2:** \[Why weakened\]

<!-- -->

- **H3:** \[Why weakened\]

<!-- -->

- **H4:** \[Why still possible / why rejected\]

### What would change the assessment

- \[Evidence that would weaken the leading hypothesis\]

<!-- -->

- \[Evidence that would strengthen an alternative\]

<!-- -->

- \[Evidence that would indicate deception or selection bias\]

### Future indicators

| Indicator     | Interpretation          |
|---------------|-------------------------|
| \[Indicator\] | \[What it would imply\] |

------------------------------------------------------------------------

## 6. Technology absorption adaptation

Use this version when analyzing cases such as ST19/Venus 175, Huawei Atlas, J-20, semiconductors, aviation, missiles, cyber tools, industrial equipment, AI systems, or supply-chain lineage.

### Core question

> Is this case evidence of external technological knowledge being acquired or absorbed, then domestically modified and iterated toward indigenous capability?

### Standard hypotheses

**H1 — Technology absorption pathway**\
A foreign-origin technical base, design, production method, expert knowledge, tooling package, component, or architecture materially shaped the domestic system.

**H2 — Normal industrial development**\
The domestic system resulted mainly from internal R&D, accumulated expertise, investment, and ordinary industrial learning.

**H3 — Selection bias**\
The case appears to fit a technology-absorption pattern because it was selected after the fact; contrary cases were ignored.

**H4 — Mixed mechanism**\
The system combines external knowledge, domestic R&D, commercial supply-chain learning, open literature, and indigenous engineering. No single pathway explains it.

**H5 — Narrative distortion**\
Public accounts exaggerate either foreign derivation or domestic originality for political, commercial, nationalist, or adversarial reasons.

### Technology-lineage evidence categories

| Category | What to look for |
|----|----|
| Foreign base | Prior foreign system, design, tooling, source code, chip architecture, aircraft, movement, subsystem |
| Access mechanism | Purchase, license, coproduction, joint venture, foreign training, reverse engineering, espionage, open literature, commercial supply chain |
| Domestic absorption | Local manufacture, maintenance, repair, modification, tooling reproduction, training pipeline |
| Modification | Added features, changed materials, new processes, new software stack, performance changes |
| Indigenous iteration | Later versions reduce dependence on original foreign base |
| Dependency residue | Continued reliance on foreign components, engines, fabs, EDA tools, IP blocks, materials |
| Contrary evidence | Independent design lineage, domestic patents, internal R&D continuity, lack of transfer pathway |

### Technology ACH matrix template

| Evidence | H1 absorption | H2 normal development | H3 selection bias | H4 mixed mechanism | Notes |
|----|----|----|----|----|----|
| Specific foreign design/tooling identified | C | I | N | C | High diagnosticity |
| Domestic production after acquisition | C | C | N | C | Medium diagnosticity |
| No identified transfer pathway | I | C | C | C | Depends on collection limits |
| Later indigenous variants | C | C | N | C | Low unless lineage shown |
| Contrary cases omitted | I | N | C | C | Tests selection bias |

### Technology judgment language

Use:

- “clean lineage case”;

<!-- -->

- “compatible with absorption but not proven”;

<!-- -->

- “capability accumulation, not pathway proof”;

<!-- -->

- “foreign-origin subsystem, indigenous platform integration”;

<!-- -->

- “mixed acquisition and build pathway”;

<!-- -->

- “requires subsystem-level analysis.”

Avoid:

- “copy” unless the evidence supports copying;

<!-- -->

- “stolen” unless the access mechanism is established;

<!-- -->

- “indigenous” without specifying whether you mean design, manufacture, integration, or operation;

<!-- -->

- “same pattern” unless the mechanism is actually comparable.

------------------------------------------------------------------------

## 7. Bias checks

### Confirmation bias

**Symptom:** You collect evidence that supports your preferred hypothesis.

**Countermeasure:** Ask what evidence would make the hypothesis unlikely.

### Satisficing

**Symptom:** You accept the first explanation that seems good enough.

**Countermeasure:** Generate alternatives before evaluating any one of them.

### Anchoring

**Symptom:** Your first estimate controls later interpretation.

**Countermeasure:** Rebuild the problem from scratch using the ACH matrix.

### Availability bias

**Symptom:** The easiest examples to remember seem most likely or most representative.

**Countermeasure:** Ask whether the remembered examples are a biased sample.

### Vividness bias

**Symptom:** A vivid anecdote outweighs broader evidence.

**Countermeasure:** Prefer representative data when available.

### Absence-of-evidence error

**Symptom:** “There is no evidence, therefore it is false.”

**Countermeasure:** Ask whether evidence should be observable if the hypothesis were true.

### Mirror imaging

**Symptom:** You assume another actor would reason as you would.

**Countermeasure:** Reconstruct their incentives, constraints, values, and misperceptions.

### Coherence trap

**Symptom:** The best story feels like the best explanation.

**Countermeasure:** Ask whether the story is supported by diagnostic evidence or merely narrative coherence.

### Over-centralization bias

**Symptom:** You assume actions reflect a coherent central plan.

**Countermeasure:** Consider accident, bureaucratic bargaining, standard procedures, confusion, local initiative, or unintended consequences.

### Hindsight bias

**Symptom:** After the outcome, it seems obvious that it was predictable.

**Countermeasure:** Reconstruct what was knowable at the time, not what is known now.

------------------------------------------------------------------------

## 8. Confidence discipline

### High confidence

Use only when:

- multiple reliable sources converge;

<!-- -->

- evidence is diagnostic;

<!-- -->

- alternatives have been seriously tested;

<!-- -->

- key assumptions are robust;

<!-- -->

- deception or selection bias has been considered.

### Moderate confidence

Use when:

- evidence supports one hypothesis more than others;

<!-- -->

- some gaps remain;

<!-- -->

- source quality is mixed;

<!-- -->

- alternatives are weakened but not eliminated.

### Low confidence

Use when:

- evidence is sparse;

<!-- -->

- hypotheses are under-specified;

<!-- -->

- evidence fits multiple hypotheses;

<!-- -->

- key claims rely on assumptions;

<!-- -->

- source reliability is weak;

<!-- -->

- the case is mainly hypothesis-generating.

### Probability language

When useful, pair verbal estimates with rough numerical ranges:

| Term                 | Suggested range |
|----------------------|-----------------|
| Remote               | \<10%           |
| Unlikely             | 10–30%          |
| Plausible / possible | 30–50%          |
| Roughly even         | 45–55%          |
| Likely               | 55–75%          |
| Very likely          | 75–90%          |
| Almost certain       | \>90%           |

Do not use numbers to create false precision. Use them to reduce ambiguity.

------------------------------------------------------------------------

## 9. ACH report skeleton

### Bottom line

\[One paragraph judgment.\]

### Confidence

\[Low / moderate / high, with reason.\]

### Why this is not proof

\[State what the evidence does not establish.\]

### Hypotheses considered

- H1: \[hypothesis\]

<!-- -->

- H2: \[hypothesis\]

<!-- -->

- H3: \[hypothesis\]

### Evidence that matters most

- \[Diagnostic evidence\]

<!-- -->

- \[Contrary evidence\]

<!-- -->

- \[Missing evidence\]

### Assessment

\[Explain which hypothesis survives best and why.\]

### Alternatives

\[Explain why other hypotheses remain possible or are weakened.\]

### Collection plan

1.  \[Evidence needed\]

<!-- -->

1.  \[Source type\]

<!-- -->

1.  \[What it would change\]

### Watch indicators

- \[Indicator\]

<!-- -->

- \[Indicator\]

<!-- -->

- \[Indicator\]

------------------------------------------------------------------------

## 10. One-line instruction

Use ACH to prevent premature closure: generate serious alternatives, externalize the evidence, privilege diagnostic and disconfirming evidence, test linchpin assumptions, and report the surviving hypothesis with uncertainty intact.

------------------------------------------------------------------------

## Source note

This skill is a condensed working adaptation of Richards J. Heuer Jr., *Psychology of Intelligence Analysis* (Center for the Study of Intelligence, CIA, 1999), especially Chapters 1–8 and 14.
