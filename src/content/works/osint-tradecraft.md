---

slug: "osint-tradecraft"
title: "OSINT Tradecraft"
subtitle: ""
route: "/intelligence-osint/osint-tradecraft/"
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
source_path: "_research/intelligence-osint/osint-tradecraft.md"
source_sha256: "43d8cd81ed47636b7e22d8c2660c2fccc3c2a0beda09894c01130378f69771b2"
word_count: 669
summary: "Structured reference guide on open-source intelligence collection, source verification, pivoting workflows, and operational security discipline."
related:
  - "/intelligence-osint/source-and-information-evaluation/"
  - "/intelligence-osint/artex/"
personal_contact_substituted: false
editorial_notes: "Preserved canonical route and curated text; stripped Jekyll wrapper tags and normalized headings."
is_flagship: false
---
<aside class="editorial-note">Author’s working synthesis of open-source intelligence tradecraft; not an official or current policy manual.</aside>

Planning, collecting, evaluating, verifying, and reporting open-source intelligence: requirement-driven search, source capture and provenance, reliability and content credibility, geolocation and chronolocation, and legal and exposure constraints. Use for public-source research, social media and imagery verification, open collection plans, and judging whether a public source carries weight.

**Sources:** US Army, ATP 2-22.9 *Open-Source Intelligence* (2012), including its legal and regulatory appendix and cyberspace awareness appendix.

## Use when

- Building a picture from public sources: media, social platforms, registries, imagery, academic and commercial data.

<!-- -->

- Verifying or geolocating a claim, image, or video that originated in the public domain.

<!-- -->

- Designing an open collection plan with attributable, defensible sourcing.

<!-- -->

- Assessing whether a public source is reliable enough to carry weight.

## Operating principle

Open source means the source is public, not that the method is casual. OSINT is a planned process with the same evidentiary burden as any other discipline, plus two extra risks: the material may be planted for you, and the collection itself may be observable.

## 1. Plan before searching

1.  Define the operational environment: the geography, actors, and infrastructure relevant to the question.

<!-- -->

1.  State the requirement and the indicator that would satisfy it. Searching without an indicator produces a file, not intelligence.

<!-- -->

1.  Identify where the answer would plausibly appear, and who would have published it.

<!-- -->

1.  Note the collection risk: does querying this source reveal interest, and to whom?

<!-- -->

1.  Set the stopping rule: how much corroboration is enough, and when does further searching stop adding discriminating value.

## 2. Collect

1.  Prefer primary publication over aggregation. Aggregators inherit and amplify errors.

<!-- -->

1.  Capture the source, the date, the retrieval time, and a copy of the content. Public pages change and disappear, and an uncaptured source cannot be defended later.

<!-- -->

1.  Collect the negative as well as the positive. What a source does not show is often diagnostic.

<!-- -->

1.  Note platform incentives. Engagement-driven content is shaped for distribution, not accuracy.

<!-- -->

1.  Keep collection within legal and policy limits, including terms of service, privacy law, and organisational restrictions. ATP 2-22.9 devotes a separate appendix to these constraints for good reason.

## 3. Evaluate before believing

1.  Assess open-source reliability: has this outlet, account, or dataset been accurate before, on this subject?

<!-- -->

1.  Assess content credibility: internal consistency, technical plausibility, corroboration by an independent origin, and whether the detail is specific enough to be checked.

<!-- -->

1.  Check for the classic tells of fabrication: reused imagery, mismatched shadows or weather, inconsistent language register, metadata that contradicts the narrative.

<!-- -->

1.  Ask who benefits from this being believed and who could have placed it.

## 4. Verify and geolocate

1.  Establish the earliest instance of the claim or image. Later appearances are not corroboration.

<!-- -->

1.  Corroborate location from at least two independent cues: signage, terrain, infrastructure, vehicle types, licence plates, vegetation, sun angle.

<!-- -->

1.  Corroborate time from at least two independent cues: weather records, shadows, event reporting, construction state.

<!-- -->

1.  Where verification fails, report the item as unverified at the point of use, not in a footnote.

## 5. Produce

1.  Separate what the source published from what you infer from it.

<!-- -->

1.  Attribute every substantive claim to a named, dated source.

<!-- -->

1.  State the collection method briefly so the consumer can judge the evidentiary weight.

<!-- -->

1.  Flag single-source findings, and flag anything that only one interested party has published.

<!-- -->

1.  Protect sources and methods in the product. Open collection can still expose a sensitive interest.

## 6. Failure modes

1.  Volume mistaken for evidence. A hundred reposts of one post is one source.

<!-- -->

1.  Screenshot without provenance. If it cannot be traced to an original, it is a rumour with a picture.

<!-- -->

1.  Confirmation search. Query terms that presuppose the conclusion will always return support.

<!-- -->

1.  Platform bias. Populations that post are not populations that exist.

<!-- -->

1.  Collection exposure. Persistent, focused querying from an attributable account is itself intelligence for the adversary.
