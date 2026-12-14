---

slug: "we-the-people-and-veritas"
title: "We The People & Veritas: Engineering Assurance Assessment of the ECI EVM Ecosystem"
subtitle: "Election Commission of India Electronic Voting Machine Assurance Review"
route: "/publications/we-the-people-and-veritas/"
format: "Preprint / Working Paper"
subjects:
  - "Cybersecurity & AI"
  - "Public Policy"
date: "2026-07-01"
date_display: "July 2026"
status_label: "Independent engineering assurance assessment (not peer reviewed)"
release_status: "private-preview-addition"
authors:
  - "Mohnish Shende"
orcid: "0009-0000-9466-3056"
doi: ""
ssrn: ""
license: "All rights reserved"
pdf_url: ""
pdf_sha256: "108c74fee963f925ee2b7d2926b3076bfe9399a76542bb332c5b86df74b1bb9f"
source_type: "pdf"
source_path: "We The People & Veritas - Engineering Assurance Assessment of the Election Commission of India Electronic Voting Machine Ecosystem - Mohnish Shende - 2026-07.pdf"
source_sha256: "108c74fee963f925ee2b7d2926b3076bfe9399a76542bb332c5b86df74b1bb9f"
word_count: 2799
summary: "An independent engineering assurance assessment of India's Election Commission EVM ecosystem, separating official claims, official evidence, and independent technical evidence across remaining assurance gaps."
related:
  - "/publications/selective-usb-supply-chain-compromise/"
personal_contact_substituted: false
editorial_notes: "Converted with repaired layout-aware PDF pipeline (SHA-256 108c74fee963). Printed TOC & running headers stripped; email substitutions: 0."
is_flagship: false
---
Engineering Assurance Assessment of the Election Commission of India Electronic Voting Machine Ecosystem

Mohnish Shende

July 2026 We The People & Veritas      ECI EVM Engineering Assurance

We The People & Veritas                                                ECI EVM Engineering Assurance

1 Abstract

This paper presents an engineering assurance assessment of publicly available evidence concerning the Election Commission of India Electronic Voting Machine ecosystem. The objective is to determine the extent to which public documentation supports official claims about the architecture, procedures, governance controls, VVPAT mechanisms, custody processes, and selected technical‑security asser‑ tions associated with the EVM system. The assessment is evidence‑based and limited to the public record. It is not a legal opinion, election‑result audit, penetration test, source‑code review, manufac‑ turing audit, or allegation that any specific election was compromised.

The methodology combines structured evidence extraction, claim normalization, traceability map‑ ping, and claim‑level reviewer evaluation. Official documentation was reviewed and decomposed into approximately 900 evidence entries, each associated with a source identifier, page reference, quo‑ tation, topic, and notes. These entries were consolidated into 33 official claims. Each claim was then evaluated using a controlled assurance framework that distinguishes official claims, official evidence, independent technical evidence, technical analysis, and assurance findings. Ratings are limited to Supported, Partially Supported, Not Independently Verifiable, and Unsupported.

The assessment found that 31 claims are Supported, one claim is Partially Supported, and one residual evidence‑inventory claim is Supported with editorial restructuring recommended. Most Supported claims are descriptive, procedural, governance, or documentation‑existence claims. They are supported because official evidence establishes that the relevant documentation, procedures, or component descriptions exist in the public source corpus. The Partially Supported claim concerns a consolidated set of technical‑security assertions involving standalone operation, absence of radio‑frequency capability, One‑Time Programmable firmware, dynamic coding, date‑and‑time stamping, and related assurance conclusions.

The principal engineering conclusion is that the public record contains strong documentary evidence for an extensive architectural, governance, procedural, operational, VVPAT, and custody framework. At the same time, engineering assurance requires distinguishing documented design from indepen‑ dently verified implementation. Remaining assurance gaps concern firmware provenance, manufac‑ turing and supply‑chain assurance, protocol transparency, independent protocol analysis, EMS secu‑ rity, audit completeness, and statistical adequacy of VVPAT verification.

2 Keywords

Electronic voting; election technology; engineering assurance; EVM; VVPAT; evidence traceability; firmware assurance; election security; public documentation; India; chain of custody; technical governance.

Mohnish Shende                                                                                        2 We The People & Veritas                                                ECI EVM Engineering Assurance

3 Introduction

Engineering assurance matters because critical public systems depend not only on stated design goals, but also on evidence that allows those goals to be traced, examined, and tested. Election tech‑ nology is a particularly sensitive domain: public confidence depends on legal legitimacy, operational discipline, institutional accountability, and technical assurance. These are related but distinct forms of confidence. A system may be carefully documented without every implementation detail being independently verified; likewise, a procedural control may reduce risk without proving that every possible failure or attack has been eliminated.

This paper addresses the engineering dimension. It examines whether publicly available evidence supports official claims about the Election Commission of India Electronic Voting Machine ecosys‑ tem. The object of assessment is not an election outcome, a legal process, or a political judgment. The object is the body of public technical and procedural material describing EVMs, Ballot Units, Con‑ trol Units, VVPAT devices, operational procedures, custody controls, and related governance arrange‑ ments.

Evidence traceability is central to this approach. A technical conclusion is more useful when a reader can trace it to a specific claim, source, page, quotation, and evaluation. Traceability also makes uncer‑ tainty visible. It separates a documented official assertion from an independently verified implemen‑ tation property, and it prevents broad conclusions from being inferred where the available evidence supports only narrower propositions.

Publicly documented systems can be independently assessed when their documents contain tech‑ nical claims, procedural claims, architectural descriptions, custody requirements, test processes, or security assertions. Such an assessment does not require privileged access to source code or manu‑ facturing records to be useful. It can identify what is well documented, what is merely asserted, what is independently corroborated, and what remains unresolved because the public evidence is incom‑ plete.

4 Scope

The assessment considered official documentation, evidence extracted from that documentation, the repository claim traceability matrix, integrated reviewer evaluations, and independent technical lit‑ erature already incorporated into the repository workflow.

The official‑document corpus includes materials concerning:

- Election Commission of India EVM and VVPAT procedures;
- EVM and VVPAT manuals and training materials;
- Mk IV EVM instruction material;
- multipost EVM material;
- the Ballot Unit, Control Unit, and VVPAT architecture as publicly described;
- polling, counting, storage, sealing, replacement, retention, and custody procedures;

Mohnish Shende                                                                                         3 We The People & Veritas                                                  ECI EVM Engineering Assurance

- VVPAT paper‑slip handling, counting, mismatch, and related procedures;
- first‑level checking, randomization, commissioning, and candidate‑setting processes; and
- procedural participation by officials, candidates, agents, observers, and related actors where documented.

The technical literature reviewed includes the independent academic analysis already represented in the repository. That literature is used cautiously. It provides engineering context and, in selected places, independent technical evidence about a machine generation examined by the authors. It is not treated as direct proof of every current‑generation property.

The scope includes architecture, governance documentation, operational procedures, hardware doc‑ umentation at the level publicly available, VVPAT procedures, and chain‑of‑custody documentation. It does not include direct access to current production hardware, source code, complete firmware im‑ ages, manufacturing records, private certification reports, supply‑chain documentation, or live elec‑ tion records.

5 Methodology

The assessment followed a structured evidence‑management methodology designed to preserve traceability and prevent unsupported inference.

First, official documents were reviewed for statements constituting technical claims, security claims, architectural descriptions, procedural safeguards, trust assumptions, hardware descriptions, firmware statements, communication statements, memory or storage statements, vote‑recording statements, VVPAT statements, manufacturing statements, testing statements, and chain‑of‑custody statements.

Second, extracted evidence was normalized into discrete evidence entries. Each entry records an evidence identifier, source identifier, source document, page number, section title where available, topic, exact quotation, official claim, descriptive technical interpretation, related findings, confidence, and notes. The resulting evidence register contains approximately 900 extracted official evidence en‑ tries.

Third, related evidence entries were grouped into distinct official claims. These claims were assigned stable identifiers from CLM-001 through CLM-033. The claim traceability matrix links each claim to its supporting evidence entries, source documents, related report volumes, and evaluation status.

Fourth, claim review packages were prepared for independent review. Each package contains the claim statement, traceability data, official evidence excerpts, source inventory, cross references, repository validation notes, and reviewer evaluation sections. This structure allows a reviewer to move from conclusion to claim, evidence, source, and page‑level quotation.

Fifth, reviewer evaluations were integrated using a controlled assurance framework. The framework distinguishes:

Mohnish Shende                                                                                           4 We The People & Veritas                                                  ECI EVM Engineering Assurance

- official claims, meaning what the source material states;
- official evidence, meaning the extracted public‑document basis for the claim;
- independent technical evidence, meaning external technical material already integrated into the repository;
- technical analysis, meaning the reasoning about what the evidence does or does not establish; and
- assurance findings, meaning the rating assigned to the claim within the defined evidentiary scope.

The controlled ratings are:

- Supported: the cited evidence supports the claim within its stated scope.
- Partially Supported: the cited evidence supports part of the claim or supports narrower propo‑ sitions than the claim appears to imply.
- Not Independently Verifiable: the claim may be officially asserted, but the public evidence does not permit independent verification.
- Unsupported: the cited evidence does not support the claim as stated.

The methodology deliberately avoids converting documented procedure into demonstrated com‑ pliance, official assertion into independent verification, One‑Time Programmable firmware into firmware authenticity, architecture into deployment assurance, or administrative control into proof of security.

6 Findings

The final evaluation covers 33 claims. The rating distribution is:

Rating                                 Count

Supported                              31 Partially Supported                    1 Supported, editorial inventory claim   1

Most claims are Supported because they are claims about documentation, procedures, component descriptions, governance processes, custody arrangements, operational workflows, or VVPAT han‑ dling. For these claims, the evidence demonstrates that the relevant official documents describe the claimed procedure, control, component role, or documentation category.

The supported claims collectively establish that the public record contains extensive official documen‑ tation for:

- EVM and VVPAT system scope and lifecycle coverage;

Mohnish Shende                                                                                       5 We The People & Veritas                                               ECI EVM Engineering Assurance

- Ballot Unit, Control Unit, and VVPAT component roles;
- legal, procedural, and administrative governance;
- warehouse security and custody processes;
- First Level Checking arrangements;
- randomization and allocation procedures;
- candidate setting and commissioning;
- symbol loading and custody controls;
- polling‑station setup and poll‑day operation;
- replacement of non‑functioning units;
- sealing controls;
- VVPAT handling and paper‑slip procedures;
- interconnection, cable, display, and component‑communication behavior as documented;
- counting and result‑display procedures;
- post‑poll custody and strong‑room handling;
- retention and clearing procedures;
- EVM Management System or related tracking workflows;
- official participation, observation, and signatures;
- accessibility arrangements;
- multipost EVM procedures;
- self‑check, diagnostic, battery, serial‑number, date/time, display‑message, or hash‑verification behavior as documented; and
- forms, certificates, annexures, registers, reports, and documented records connected with EVM/VVPAT procedures.

One claim, CLM-006, is Partially Supported. It combines multiple technical‑security assertions con‑ cerning standalone operation, no wireless or radio‑frequency capability, One‑Time Programmable software, dynamic coding, date‑and‑time stamping, and candidate‑allocation or randomization con‑ clusions. The public official evidence supports that these claims are stated in official material, and independent technical literature is consistent with some narrower architectural observations about an earlier examined machine. However, the broader assurance conclusions require additional ev‑ idence. In particular, public documentation does not independently establish current production hardware composition, firmware provenance, protocol security properties, timestamp‑log integrity, or the proposition that randomization makes tampering futile.

The residual claim, CLM-033, is Supported as an evidence‑inventory statement with editorial restruc‑ turing recommended. It preserves official evidence that is procedural, introductory, contextual, or not yet consolidated under a more specific claim.

7 Remaining Assurance Gaps

The assessment identifies unresolved engineering questions that remain because the public evidence corpus does not fully address them. These are evidence gaps, not evidence of compromise.

Mohnish Shende                                                                                       6 We The People & Veritas                                                ECI EVM Engineering Assurance

The principal remaining assurance gaps concern firmware provenance. Public evidence does not fully establish how approved firmware is built, verified, transferred, programmed, authenticated, or inde‑ pendently checked against deployed units. One‑Time Programmable or non‑reprogrammable stor‑ age can constrain post‑programming modification of a genuine chip, but it does not by itself establish that the programmed firmware was correct, authorized, or equivalent to an approved source.

Manufacturing and supply‑chain assurance also remain open questions in the public record. Stronger assurance would require evidence concerning component authenticity, chip programming controls, board‑level inventories, statistically meaningful sample inspection, and mechanisms for detecting substituted or unauthorized components.

Protocol transparency is another unresolved area. Public evidence refers to communication and dy‑ namic coding, but does not provide the level of protocol specification, authentication model, fresh‑ ness mechanism, key‑management architecture, replay protection, error handling, or independent test results needed to evaluate protocol security in detail.

The security of EVM Management System workflows and related administrative software is not fully established by the public technical evidence reviewed here. Documentation may describe inventory, status, or process tracking, but that does not itself establish software security, access‑control robust‑ ness, audit‑log integrity, or resistance to administrative misuse.

Audit completeness remains distinct from the existence of logs or procedures. Date‑and‑time stamp‑ ing, forms, certificates, seals, and VVPAT paper records can support reconstruction and accountability, but independent engineering assurance would require evidence about integrity protection, retention, access control, completeness of recorded events, and procedures for independent interpretation.

Finally, the statistical adequacy of VVPAT verification depends on sampling design, risk limits, contest margins, escalation rules, and operational execution. The existence of VVPAT procedures supports procedural documentation, but it does not by itself resolve all statistical assurance questions.

Absence of evidence is not evidence of absence. The gaps described above do not prove compromise, defect, or misuse. They identify areas where the public record is insufficient to support stronger inde‑ pendent engineering assurance.

8 Limitations

This assessment is limited to publicly available material and repository‑managed evidence. It does not establish the state of any specific machine, batch, constituency, polling station, election, ware‑ house, or production process.

The assessment does not include a penetration test, source‑code review, firmware extraction, hard‑ ware teardown, radio‑frequency emissions test, manufacturing audit, supply‑chain audit, statistical risk‑limiting audit, or live operational audit.

The assessment does not establish that any specific election was compromised. It also does not es‑ tablish that every aspect of the EVM ecosystem has been independently verified.

Mohnish Shende                                                                                         7 We The People & Veritas                                                ECI EVM Engineering Assurance

Official documentation demonstrates intended design, stated procedure, and governance structure. It does not automatically demonstrate implementation correctness, field compliance, production‑ unit authenticity, firmware authenticity, or operational effectiveness.

Administrative controls may reduce risk and improve accountability, but they do not eliminate all tech‑ nical, insider, supply‑chain, substitution, procedural, or implementation risks.

9 Discussion

The central contribution of this assessment is not a new attack analysis, but a traceable engineering assurance framework. By decomposing official material into evidence entries, consolidating those en‑ tries into claims, and evaluating the claims under controlled rating definitions, the repository makes the evidentiary basis of each conclusion inspectable.

This approach is useful for election technology because public debate often conflates different forms of assurance. A documented control is not the same as evidence that the control was executed in every case. A hardware architecture is not the same as proof of production‑unit authenticity. One‑ Time Programmable firmware is not the same as proof of firmware provenance. VVPAT procedures are not the same as a complete statistical audit design. These distinctions are not rhetorical; they are basic engineering boundaries.

The public documentation reviewed here is substantial. It describes many operational and procedu‑ ral controls across the EVM lifecycle. That documentation has engineering value because it defines intended roles, steps, responsibilities, records, and safeguards. It also provides an evidentiary foun‑ dation for evaluating how the system is supposed to work.

At the same time, transparency is strongest when documentation extends beyond procedure into independently verifiable technical artifacts. Future independent work would benefit from protocol specifications, cryptographic design documents, component inventories, build and programming records, firmware verification mechanisms, independent laboratory reports, EMS security docu‑ mentation, VVPAT sampling analysis, and reproducible methods for validating deployed‑device properties.

Reproducibility is also important. A claim‑level evidence archive allows independent reviewers to in‑ spect the source basis for each conclusion without rereading entire manuals. It also permits future re‑ visions to add, correct, or supersede evidence entries while preserving the chain from claim to source to evaluation.

The appropriate engineering posture is therefore neither presumption of failure nor presumption of complete assurance. The public record supports an extensive documented framework. It does not independently verify every implementation, manufacturing, firmware, protocol, or operational prop‑ erty relevant to high‑assurance election technology.

Mohnish Shende                                                                                        8 We The People & Veritas                                                 ECI EVM Engineering Assurance

10 Conclusion

The repository demonstrates strong documentary evidence supporting the existence of an extensive documented architectural, governance, procedural, and operational framework for the Election Com‑ mission of India EVM ecosystem.

At the same time, engineering assurance requires distinguishing documented design from indepen‑ dently verified implementation. The assessment neither demonstrates compromise nor complete verification. It supports a more precise conclusion: the public evidence strongly documents the in‑ tended framework and many official procedures, while leaving important implementation, manufac‑ turing, firmware, protocol, audit, and statistical‑assurance questions unresolved.

No finding in this assessment should be interpreted as evidence that any specific election was com‑ promised or that every aspect of the system has been independently verified.

11 Availability

The complete evidence archive accompanying this assessment is publicly available at:

Repository: [https://github.com/MohnishShende/ECI‑EVM‑Engineering‑Assurance](https://github.com/MohnishShende/ECI‑EVM‑Engineering‑Assurance)

The repository contains:

- The complete evidence register (~900 evidence entries).
- The claim traceability matrix.
- Reviewer evaluations for all 33 claims.
- Individual claim review packages.
- Reference register.
- Validation reports.
- Supporting documentation used in this assessment.

The GitHub repository is the authoritative source for the evidence corpus, traceability data, and vali‑ dation materials referenced throughout this paper. Readers may independently inspect every claim, supporting evidence entry, source citation, and assurance finding presented in this assessment.

12 References

Election Commission of India. Manual on Electronic Voting Machine and VVPAT.

Election Electronic Voting Machine and Voter Verifiable Paper Audit Trail.

Electronic Voting Machine Mk IV Instruction Manual.

Mohnish Shende                                                                                       9 We The People & Veritas                                                   ECI EVM Engineering Assurance

EVM Multipost.

Prasad, Hari K., et al. Security Analysis of India’s Electronic Voting Machines.

Mohnish Shende                                                                                      10
