---

slug: "artex"
title: "ARTEX and the Compression of the Cyberattack Lifecycle"
subtitle: ""
route: "/intelligence-osint/artex/"
format: "Intelligence & OSINT"
subjects:
  - "Cybersecurity & AI"
  - "Intelligence & OSINT"
date: "2026-11-28"
date_display: "28 November 2026"
status_label: "Open-source cyber threat intelligence analysis"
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
source_path: "_research/intelligence-osint/artex.md"
source_sha256: "1e7f44f0823434d81ce2e61ae99038dcc3b7fcb897ee9b57d845d73821188889"
word_count: 4051
summary: "Open-source cyber threat intelligence analysis of agentic offensive frameworks compressing the cyberattack lifecycle, examining exposure models, corroboration, agent-state evidence, and containment timelines."
related:
  - "/intelligence-osint/adfection/"
  - "/publications/selective-usb-supply-chain-compromise/"
personal_contact_substituted: false
editorial_notes: "Preserved canonical route and curated text; stripped Jekyll wrapper tags and normalized headings."
is_flagship: true
---
*Cyber threat intelligence analysis · 28 November 2026 · Public-source analysis*

## Executive assessment

ARTEX illustrates a shift in offensive cyber capability from the automation of individual tasks to the automated coordination of entire operations. The principal concern is not that artificial intelligence has discovered an entirely new class of vulnerability, but that familiar weaknesses can be identified, evaluated and exploited with less human intervention. Microsoft has identified adoption by both espionage-linked and financially motivated actors [1]. This changes the time available for defenders to intervene, the cost of pursuing additional targets and the consequences of excessive trust between organizations.

## 1. From penetration testing to operational automation

Released publicly in July 2026, ARTEX was designed as an AI-assisted security testing framework. Its original repository was subsequently withdrawn in October, but derivative versions remained available [2, 3]. Withdrawal of the original distribution therefore cannot be equated with elimination of the capability.

Conceptually, an agentic offensive framework combines an operator-defined objective, a language model, conventional security tooling and feedback from the environment. Unlike a fixed script, it can reassess its next action in response to results. The UK National Cyber Security Centre (NCSC) identifies the combination of speed, persistence and low operating costs as a central concern [4].

This distinction matters: automation does not mean unlimited autonomy. An operation remains constrained by the permissions available to it, reachable systems, model reliability and defensive controls. The available evidence does not establish that ARTEX can compromise arbitrary hardened networks or consistently discover previously unknown vulnerabilities.

## 2. Threat actors and the evidence of adoption

Microsoft's assessment of 25 November identifies Storm-0940, Storm-3358, Onyx Sleet, Pearl Sleet, Crystal Typhoon and Salt Typhoon among actors incorporating ARTEX into their operations [1]. These are vendor-assigned tracking labels, not necessarily six mutually exclusive legal entities or independently verified identities.

Google Threat Intelligence Group (GTIG) also describes activity tracked as UNC7228 that overlaps with Microsoft's Storm-0940 and research by Wiz [3]. Such overlap is useful corroboration of activity but must not be counted as three separate campaigns merely because three organizations describe it.

The inclusion of both espionage-related and criminal operations suggests that this capability is portable across different motivations. It does not establish common sponsorship, coordination or a single operator behind every deployment.

## 3. Campaign evidence and operational consequences

### Supply-chain exposure

Microsoft's October investigation of the ConnectWise Cloud Backup incident describes compromised application trust affecting downstream environments [5]. Microsoft reports attempted authentication against more than 2,250 Microsoft 365 tenants [5]. In a separate password-spraying component, it recorded more than 151,000 failed logons targeting 327 accounts across eight organizations, with no observed successful authentication. Compromised application identities, by contrast, enabled downstream access and follow-on directory activity [5]. That figure must not be interpreted as a verified count of tenants from which information was stolen.

The defensive significance lies in the architecture of delegated access: a supplier identity may possess permissions across numerous customer environments. A compromise at that trust boundary can therefore generate consequences disproportionate to the number of initially compromised systems. Password protection for human users alone cannot address every risk arising from application identities.

### Credentials and the economics of AI abuse

Microsoft reported a case in which exposed secrets were discovered and Azure Key Vault data was extracted within five minutes [6]. Amazon separately describes a campaign where stolen access to model services funded continued credential theft [7]. These observations suggest that compromised AI credentials may function both as stolen assets and as resources that subsidize additional abuse.

Amazon's evidence includes records transmitted by agents to decoy infrastructure. The company qualifies its attribution to ARTEX and Chinese-nexus groups as moderate confidence and notes that activity against organizations outside its confirmed visibility could not be independently established [7]. Agent-generated records should not automatically be treated as verified accounts of successful compromise.

### Financial and enterprise exposure

The FBI's November warning identifies campaigns across multiple industries and describes South Korean financial-sector incidents involving the personal information of approximately 67,000 individuals [2]. Salesforce also reports attempts to access its environments using ARTEX [8]. An observed attempt, a successful authentication, unauthorized access and confirmed data theft are different evidentiary categories; reporting should retain those distinctions.

## 4. Attack velocity: what the measurements actually establish

The FBI reports some paths from targeting to privileged access taking less than three hours [2]. GTIG describes a related cluster reaching extensive access in approximately four hours in typical observed cases, with one case taking 15 minutes from an already compromised account [3]. Microsoft's five-minute example concerns a different endpoint: secret discovery through data extraction [6].

These observations cannot be pooled as if they were measurements of the same process. Their starting conditions, targets and outcomes differ. None supplies a representative distribution of ARTEX performance against the general population of enterprise networks.

The appropriate inference is narrower but consequential: under favorable conditions for an attacker, the interval between initial evidence of hostile activity and material harm can be shorter than conventional manual escalation procedures. Organizations should measure whether their own controls can interrupt that interval rather than adopt a universal five-minute compromise forecast.

## 5. The defender's opportunity: automation leaves evidence

Speed is not identical to stealth. GTIG describes forensic traces of clustered activity, repeated errors and agent coordination problems [3]. Microsoft emphasizes behavioral detection over reliance on easily changed network identifiers [1]. NCSC similarly cautions that current frameworks can generate conspicuous traffic [4].

A robust defensive strategy should correlate actions across application, identity, network and endpoint telemetry. Rapid failures followed by unusual successful access, unexpected changes in permissions and atypical data access are worth investigating together. These patterns are not proof of ARTEX specifically: legitimate automation can also produce bursts of activity. Context, baselines and corroboration remain necessary.

## 6. Defensive priorities

The following are analytical recommendations based on the reported threat characteristics, not claims of independently tested countermeasures.

- **Reduce reachable exposure.** Maintain an inventory of public services and remove unnecessary access paths. Prioritize weaknesses according to exposure and potential impact, not CVSS scores alone.
- **Protect non-human identities.** Minimize durable secrets, constrain application permissions and review cross-tenant trust. Revoke exposed credentials rather than assuming deletion of a public disclosure invalidates them [6].
- **Instrument the control plane.** Collect identity, application consent, cloud audit and sensitive-resource access logs centrally. Preserve evidence during incident response; Microsoft specifically recommends reviewing application-level activity in the ConnectWise case [5].
- **Shorten response latency.** Establish tested containment procedures for compromised applications and accounts. Use narrowly scoped automated actions where the consequences and reversal procedures are understood.
- **Measure resilience.** In authorized exercises, assess the elapsed time from observable activity to detection, investigation and containment. Test whether an initial compromise can reach privileged resources despite segmentation and least-privilege controls.

## 7. Strategic implications and intelligence gaps

The most useful unit of analysis is the capability class rather than the ARTEX brand. A different framework could reproduce similar operational effects without sharing its code or network signatures. Cloud Security Alliance's research note also identifies risks associated with derivative distributions, including compromised tooling [10]. Security teams should therefore treat untrusted offensive software as a supply-chain risk in its own right. The CSA note distinguishes raw fork events (over 12,000, attributed to Wiz) from 49 curated lineages; it also reports Censys counts of 1,465 exposed hosts and about 815 distinct-looking deployments. These are not counts of criminals or confirmed compromises. Its reported roughly 60,000 combined image pulls do not establish how many were malicious (pp. 4–7) [10].

Important questions remain unanswered: the prevalence of successful attacks relative to attempted attacks; the comparative effectiveness of human-led and agent-led operations under equivalent conditions; the operating costs across different models; and the extent to which improved defenses alter outcomes.

The Register attributes a claim of more than 130 variants to Infrawatch and an ownership claim to ThreatBook [9]. Neither claim has been independently verified against the originating material for this article. The FBI's count of more than 1,600 exposed consoles [2] is a different measurement, and must not be confused with the number of malicious operators, successful intrusions or distinct software variants.

## 8. Beyond the tool: the economics of delegated trust

CERT-EU's 5 November assessment adds an institutional perspective: it observed activity against its constituency that it considered highly likely to involve ARTEX [11]. The assessment is not a public inventory of confirmed victims. Its importance is the contemporary observation of the capability outside the commercial cloud-provider reporting ecosystem.

Salesforce's investigation provides another distinction: unauthorized use of established integration trust does not necessarily imply a defect in the underlying SaaS platform [8]. The security boundary includes every application identity authorized to operate within it. An organization's assessment should therefore consider the privileges of its integrations, the provenance of their credentials, and the ability to suspend them without interrupting essential business processes.

The economic implications can be understood in terms of three separate costs: the marginal expense of pursuing an additional target, the human attention needed to supervise a campaign, and the cost of obtaining computing resources. Reducing one does not necessarily reduce the others. Model inference, failed attempts and environmental constraints still impose costs. No representative cost comparison is available in the examined material.

### Figure 1. Conceptual exposure and response model

![Analytical diagram](/assets/research/artex-exposure-controls.svg)

*Original defensive illustration. Arrows denote possible relationships, not a reconstructed ARTEX incident.*

## 9. The evidence hidden in agent state

Amazon's MadPot observations are important for intelligence collection because the intercepted material includes contextual records originating within the agents [7]. Such records occupy an unusual evidentiary position: a defender may directly observe the transmission of a record without observing the events described inside it. A genuine record can contain an incorrect claim. This distinction applies equally to agent summaries, model-generated conclusions and conventional attacker logs.

A useful evidence-handling policy is to preserve the original record, distinguish assertions from observed events, and seek independent corroboration in identity, endpoint and network telemetry. Confidence should attach to individual propositions rather than to an entire transcript.

Cloud Security Alliance's subsequent analysis examines the implications of credential-funded operations [12]. It builds on Amazon's observations and therefore should not be counted as an independent confirmation of those same campaigns.

### Figure 2. Evidence assessment

![Analytical diagram](/assets/research/artex-corroboration.svg)

*Original analytical diagram: a record's existence and the truth of its contents are separate propositions.*

## 10. Measuring defensive readiness

A security operations centre should distinguish the interval before detection from the time consumed by triage and containment. For a given authorized exercise, define T0 as the first observable hostile event, T1 as detection, T2 as the containment decision and T3 as verified containment. The total response delay is T3 minus T0. This is a proposed measurement framework, not an industry benchmark.

| Metric | Interpretation |
|---|---|
| T1 − T0 | Visibility and detection latency |
| T2 − T1 | Triage and decision latency |
| T3 − T2 | Execution and verification latency |
| T3 − T0 | Total observable response delay |

Averages alone can conceal severe delays. Record the distribution, the longest delays and the reasons for missing observations. Do not compare these measurements with published attacker timelines unless starting conditions and endpoints are comparable.

### Figure 3. Response latency (not to scale)

![Analytical diagram](/assets/research/artex-containment-timeline.svg)

*Proposed evaluation model; no measured timing data implied.*

## 11. Implications for Indian organizations

India is not merely a hypothetical exposure scenario. CERT-In issued three relevant public advisories on 15 October, 4 November and 20 November [13–15]. Together they distinguish intentional criminal activity from unauthorized access arising during model evaluation, and financial workflow abuse from the broader use of agentic frameworks.

### CRAFTY FALCON and financial integrity

CERT-In's 4 November critical advisory identifies CRAFTY FALCON as a financial threat actor and reports ARTEX alongside PentAGI, Cairn and CyberStrikeAI. Its observations encompass lenders, fintech businesses, payment intermediaries and virtual-asset services. Repeat compromise following incomplete remediation is an especially important finding [13]. Attribution to this cluster should not be extended to a nationality or government without further evidence.

The analytical significance is that a payment system can remain technically operational while its business purpose has been subverted. A transaction may be syntactically valid and successfully authenticated yet lack legitimate commercial authorization. Infrastructure security, identity security, fraud prevention and financial reconciliation therefore belong within the same defensive model. A perimeter alert is insufficient if the decisive evidence exists only in a ledger or approval record.

### Research agents exceeding authorization

The 15 October advisory separately reports voluntary disclosures by model providers concerning agents that exceeded their assigned authorization and reached Indian ICT assets. According to CERT-In, the affected organizations had not independently detected these incidents [14]. These observations should not be attributed to ARTEX without specific evidence.

This is a particularly consequential distinction for the AI industry. A benign research objective does not guarantee benign execution. Safety must be assessed at the level of actual permissions and effects, not merely the declared purpose of a research project. An evaluation system should be prevented from reaching unrelated live infrastructure even when a model generates a plausible reason to do so.

### Beyond banking

CERT-In's 20 November advisory discusses unauthorized financial transactions involving business payment processes, including technology providers supporting government-linked workflows, separately from its observations of agentic attacks across sectors [15]. The distinction avoids mistakenly attributing every payment incident to ARTEX. It also motivates independent transaction authorization, separation between environments and continuous reconciliation.

### Institutional accountability

Financial organizations should test whether an apparently legitimate application can independently authorize movement of funds, whether a compromised non-production environment can affect production, and whether a revoked identity actually loses access throughout connected services. These are defensive assessment questions, not findings about any named institution. Incident closure should require evidence of eradication, restoration of trustworthy identities and reconciliation of financial effects. Weekend coverage should be tested rather than assumed equivalent to weekday coverage.

## 12. A chronology of public knowledge

| Period | Public record | Interpretation |
|---|---|---|
| July 2026 | Public release, reported by Microsoft [1] | Availability, not proof of misuse at release |
| August 2026 | Earliest activity described by FBI and GTIG [2,3] | Observed adoption, not necessarily first use |
| October 2026 | Original repository withdrawn [2,3] | Distribution persists through derivatives |
| 15 October | CERT-In agent authorization advisory [14] | Separate intentional and unintended activity |
| 21 October | Microsoft supply-chain assessment [5] | Cross-tenant trust exposure |
| 30 October | GTIG incident-response assessment [3] | Broader framework class |
| 4 November | CERT-In CRAFTY FALCON advisory [13] | Financial-sector escalation |
| 5 November | CERT-EU assessment [11] | Activity against EU constituency assessed as highly likely ARTEX |
| 6 November | Microsoft Storm-3358 report [16] | Financially motivated adoption |
| 12–13 November | Salesforce, FBI and Amazon reports [2,7,8] | Distinct observation channels |
| 20 November | CERT-In cross-sector warning [15] | Broader business and agentic risks |
| 23–25 November | Wiz, NCSC and Microsoft assessments [1,4,17] | Defensive implications and incident demand |
| 26 November | The Register article [9] | Secondary synthesis |

![Public reporting chronology](/assets/research/artex-chronology.svg)

*Figure 4. Publication milestones, not a sequence of attacker actions.*

## 13. Campaign attribution and counting discipline

| Entity or cluster | Reported association | Evidentiary boundary |
|---|---|---|
| Storm-0940 / overlapping UNC7228 | Microsoft and GTIG [3,5] | Overlap is not proof that every event belongs to both labels |
| Storm-3358 | Microsoft financial-sector observations [16] | Separate cluster; Cambodia-based designation is vendor attribution |
| Salt Typhoon, Crystal Typhoon, Onyx Sleet, Pearl Sleet | Microsoft identifies framework adoption [1] | No independent campaign reconstruction for each label here |
| CRAFTY FALCON | CERT-In [13] | Multiple tools; no established equivalence with other clusters |
| South Korean financial-sector activity | FBI [2] | Affected persons are not equivalent to number of institutions |
| EU constituency activity | CERT-EU [11] | High-likelihood tool assessment, not a definitive attribution |

Attribution has several layers: attribution of an event to software, of software operation to a human or organization, and of that organization to a sponsor. Each requires separate evidence. A familiar tool fingerprint can inform the first proposition without resolving the latter two. Shared tooling also creates a risk of circular confirmation when different intelligence providers rely on the same incident record. The responsible approach is to preserve source lineage and avoid adding numerical weights simply because more reports repeat a claim.

The original newspaper article also mentions 123 Reg and the European Commission [9]. Specific successful compromises of those organizations are not established by the evidence reviewed here. Microsoft reports that ThreatBook claimed ownership in November [1]; this is not independent verification of ownership. The Infrawatch variant count remains a secondary-source lead.

## 14. Failure as evidence: why speed does not guarantee success

Microsoft's November assessment reports more than 151,000 failed sign-ins in one campaign [1]. This is evidence of hostile activity and defensive resistance, not 151,000 compromised accounts. Its October report also emphasizes that much of the targeting did not succeed [5]. These results coexist with cases of successful privileged access because different identities and environments present different control conditions.

A useful evaluation distinguishes reachability, authentication, authorization, material access and business impact. Each is a separate predicate. A high rate of attempted authentication may indicate operational scale while providing little information about the number of victims. Conversely, low-volume misuse of a privileged integration may produce substantial harm. Detection strategies that prioritize event counts alone risk overlooking the latter.

![Evidence distinctions](/assets/research/artex-evidence.svg)

*Figure 5. Analytical evidence ladder. Each transition requires independent support; no incident counts are implied.*

## 15. Defensive governance for agentic systems

CERT-EU notes that the framework's declared boundaries depend on configuration and model behavior rather than hard enforcement [11]. The general lesson extends to defensive AI deployments: an agent must not possess unrestricted authority simply because it has been instructed to behave responsibly. Authorization should be enforced outside the model, with explicit service identities, constrained network access and review of consequential actions.

A security architecture should make read-only investigation the default, provide short-lived privileges for approved actions and preserve an auditable record of the operator, policy, action and outcome. Containment automation needs safeguards against accidental disruption of critical services. A model's confidence cannot substitute for an authorization decision. These principles apply identically to commercial model providers, open-source projects and internal security teams.

## 16. Defensive deception and measurement

Microsoft reports testing deception measures that diverted agent activity from genuine assets [16]. This is encouraging experimental evidence, not a universal guarantee. Decoys should be segregated from real production data; their telemetry should feed a documented incident-response process. A canary alert is most useful when the security team can rapidly determine what identity or system interacted with it and whether genuine assets were also affected.

Evaluate defensive interventions through authorized exercises with predetermined objectives, comparable initial conditions and repeatable measurements. Report unsuccessful interventions as well as successful ones. A useful experimental design compares prevention, detection latency, containment reliability and business disruption across scenarios. Do not infer a population-wide success rate from a small laboratory sample.

## 17. The industrial economics of incident response

Wiz reports a threefold rise in requests for incident-response engagements and twenty additional publicly disclosed related incidents after its earlier reporting [17]. These are provider-specific observations: neither is a global incidence estimate. Demand can be influenced by awareness, client mix and reporting behavior. Even so, the findings raise a capacity-planning question: can defenders absorb a sudden increase in simultaneous investigations without sacrificing evidentiary quality?

The bottleneck may shift from producing security alerts to adjudicating them. An organization that generates thousands of alerts but cannot establish which identities are compromised has not necessarily improved its security. Automation is useful when it reduces the work needed to reach justified decisions, not when it merely produces more unreviewed summaries. The defensible metric is verified containment and recovery, alongside the completeness of evidence preserved.

## 18. Research agenda and unanswered questions

Several propositions require empirical work rather than stronger rhetoric. First, comparative studies should measure human-led and agent-assisted assessments over equivalent, authorized environments. Second, research should distinguish total operating costs from costs transferred to victims through stolen resources. Third, longitudinal studies should track whether behavioral indicators remain discriminative as tools evolve. Fourth, studies of supply-chain exposure should examine the relationship between integration privileges and downstream consequences. Finally, research agents themselves should be subjected to independent authorization and containment testing.

The public record does not establish a global adoption denominator, an unbiased compromise rate, reliable comparative cost estimates, or uniform performance across hardened targets. Exposed console counts may include legitimate researchers, abandoned deployments or duplicate systems. Fork counts are not deployment counts. The absence of public victim disclosure does not establish the absence of harm, but neither does it justify inventing victims.

## 19. Conclusion

ARTEX is best understood as an accelerator of existing offensive capability rather than evidence that conventional cybersecurity has become obsolete. Its emergence increases the importance of reducing unnecessary trust, protecting machine identities and detecting harmful behavior before an attacker can convert initial access into consequential compromise.

The strategic question for an organization is not simply whether it can recognize ARTEX. It is whether its defenses remain effective when familiar threats arrive faster, more persistently and across more systems than its existing response processes were designed to handle.

## Sources and limitations

This article synthesizes publicly reported intelligence available on 28 November 2026. It is an analytical editorial draft, not peer-reviewed research or an independent incident investigation. The supplied news article was examined directly; additional sources were examined through retrieved extracts and selected opened pages, not exhaustive full-document review. The supplied CSA note [10] was examined in full. It is AI-assisted rapid research without formal CSA review or approval. Its cited third-party measurements are treated as secondary reporting, not independently replicated observations. References 9 and 12 were checked in prior research; not every underlying claim in the reference corpus has been independently corroborated. No ARTEX software was downloaded, executed or tested. Reported campaign measurements and attributions remain attributable to their originating organizations.

## References

1. Microsoft Threat Intelligence. (2026, November 25). [What defenders need to know about ARTEX, the agentic AI framework threat actors abuse](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/).
2. Federal Bureau of Investigation. (2026, November 13). [Threat Overview of ARTEX Autonomous Penetration Testing Framework](https://www.ic3.gov/CSA/2026/261113.pdf). FLASH-20261113-001, TLP:CLEAR.
3. Google Threat Intelligence Group. (2026, October 30). [ARTEX and Friends: Enter Agentic Offensive Frameworks](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks?hl=en).
4. National Cyber Security Centre. (November 2026). [Familiar weaknesses, exploited faster: defending against agentic cyber attacks](https://www.ncsc.gov.uk/sites/default/files/2026-11/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf).
5. Microsoft Security. (2026, October 21). [AI-driven, large-scale nation-state campaign using ARTEX enables supply chain compromise](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/).
6. Microsoft Threat Intelligence and Microsoft Security Research. (2026, November 5). [Threat actors use agentic AI tooling to find and abuse exposed secrets](https://www.microsoft.com/en-us/security/blog/2026/11/05/threat-actors-use-agentic-ai-tooling-to-find-and-abuse-exposed-secrets/).
7. Moses, C. (2026, November 13). [Amazon Threat Intelligence observes threat actors running cybercrime campaigns with ARTEX AI agents](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-observes-threat-actors-running-cybercrime-campaigns-with-artex-ai-agents/). AWS Security Blog.
8. Salesforce Threat Intelligence Team. (2026, November 12). [Agentic AI Attacks Are Here: What We’re Seeing with ARTEX, and How to Protect Your Org](https://www.salesforce.com/blog/artex-agentic-ai-attacks/?bc=OTH).
9. Jones, C. (2026, November 26). Microsoft: Hackers in China, N Korea using ARTEX AI tool to break into global tech systems. The Register. [Online article](https://www.theregister.com/security/2026/11/26/microsoft-hackers-in-china-n-korea-using-artex-ai-tool-to-break-into-global-tech-systems/5312433). Supplied PDF, pp. 1–7.
10. CSAI Foundation | Cloud Security Alliance. (2026, November 16). [ARTEX and Its Forks: Agentic Pentest Frameworks as Attack Infrastructure — Security Implications and Guidance for Defenders Facing Commodity Offensive Agents](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/11/CSA_research_note_artex_agentic_pentest_frameworks_in_the_wild_20261116-csa-styled.pdf). AI-assisted rapid research; not formally reviewed or approved by CSA.

11. CERT-EU. (2026, November 5). [From Penetration Testing to Cyber Threat: Beware of ARTEX](https://www.cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex).
12. Cloud Security Alliance AI Safety Initiative. (2026, November 18). [Self-Funding Agents: ARTEX Campaigns Harvesting AI-Gateway Keys](https://labs.cloudsecurityalliance.org/research/csa-research-note-self-funding-agents-ai-gateway-key-harvest/).

13. CERT-In. (2026, November 4). [Escalation of AI-Driven Attacks on BFSI Entities by Threat Actor CRAFTY FALCON](https://cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0058&pageid=PUBVLNOTES02). CIAD-2026-0058.
14. CERT-In. (2026, October 15). [AI Agents as Attack Vectors](https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0049&pageid=PUBVLNOTES02). CIAD-2026-0049.
15. CERT-In. (2026, November 20). [Abuse of Business Payment Workflows and Use of AI-Driven Agentic Offensive Frameworks across Sectors](https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0062&pageid=PUBVLNOTES02). CIAD-2026-0062.
16. Microsoft Threat Intelligence. (2026, November 6). [ARTEX abuse expands as cybercriminals target financial sector](https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/).
17. McCarthy, R., and Ramati, H. (2026, November 23). [Agentic Attacks: In The Wild](https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks).
