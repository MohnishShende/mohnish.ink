---

slug: "selective-usb-supply-chain-compromise"
title: "Marketplace-Mediated Selective USB Supply-Chain Compromise: A Threat Model for Adversarial Sellers, Recipient Targeting, and Malicious Storage Devices"
subtitle: ""
route: "/publications/selective-usb-supply-chain-compromise/"
format: "Preprint / Working Paper"
subjects:
  - "Cybersecurity & AI"
date: "2026-09-02"
date_display: "2026"
status_label: "SSRN working paper; peer review not established"
release_status: "live-approved-baseline"
authors:
  - "Mohnish Shende"
orcid: "0009-0000-9466-3056"
doi: "10.2139/ssrn.7432338"
ssrn: "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7432338"
license: "The registered SSRN work is recorded as CC BY 4.0. This site does not revoke that recorded license."
pdf_url: "/assets/documents/selective-usb-supply-chain-compromise.pdf"
pdf_sha256: "0070543774b4c5cb3b8b69cf67957f33d6cfeccd13d7fa6f9910c3026ff63e9b"
source_type: "latex+bibtex-pandoc"
source_path: "assets/documents/selective-usb-supply-chain-compromise.pdf"
source_sha256: "0070543774b4c5cb3b8b69cf67957f33d6cfeccd13d7fa6f9910c3026ff63e9b"
word_count: 6600
summary: "Develops a formal threat model for marketplace-mediated selective USB supply-chain attacks in which adversarial sellers target specific recipients with malicious storage hardware, analyzing detection asymmetry and defensive controls."
related:
  - "/intelligence-osint/artex/"
  - "/intelligence-osint/adfection/"
personal_contact_substituted: false
editorial_notes: "Converted from latex+bibtex-pandoc reconciled against approved 9-page PDF (SHA-256 0070543774b4). Email substitutions: 0."
is_flagship: true
---
<h2 id="abstract">Abstract</h2>
<p>This paper introduces a theoretical threat model in which an adversarial or compromised online marketplace seller selectively supplies malicious USB storage devices to targeted recipients using information obtained through ordinary commercial transactions. Unlike conventional USB baiting, opportunistic removable-media infection, or broad hardware supply-chain compromise, the proposed mechanism combines legitimate marketplace trust, seller access to recipient information, selective device substitution, and the technical capabilities of malicious USB firmware or concealed storage modifications. The model examines the adversary’s position in the transaction, available targeting information, device preparation methods, delivery pathway, execution opportunities, detection asymmetries, and constraints on practical deployment. Existing USB-security literature establishes the technical feasibility of malicious peripherals and compromised storage devices, while historical interdiction and supply-chain cases demonstrate the broader plausibility of manipulating hardware prior to delivery. To move the model beyond assertion, its two enabling preconditions—seller visibility of recipient identity before dispatch, and seller control over which physical unit fills an order—are instantiated against publicly documented Amazon fulfillment behaviour, which shows both holding simultaneously for merchant-fulfilled orders and both failing under platform fulfillment. The paper does not claim evidence of observed marketplace campaigns of this precise form. Instead, it develops a structured attack model, identifies enabling conditions and detection gaps, compares the threat with adjacent attack classes, and proposes defensive and research implications.</p>

<p><em>Keywords: threat modeling, USB security, supply-chain security, hardware security, online marketplaces, targeted attacks, removable media</em></p>

<h2 id="introduction">Introduction</h2>
<p>Online marketplaces have become a dominant channel through which individuals and organizations acquire commodity electronics, including USB storage devices. A buyer who wants inexpensive or high-capacity storage places an order; a seller receives the fulfillment information necessary to complete the transaction; a device arrives that the recipient has every reason to trust and use. This paper asks a question that the existing USB-security literature begins one stage too late to answer: <em>who gets to choose which device reaches which person, and what information allows that choice?</em></p>
<p>Most USB-security work begins with the device or the host. A substantial body of research documents that USB peripherals can embody malicious behavior below or outside the conventional file layer, from firmware-level reprogramming to device-class impersonation and trust-boundary failures across USB versions 1 through Type-C <span class="citation" data-cites="nissim2017usbbased lu2021badusbc tian2018sok">(Nissim et al. 2017; Lu et al. 2021; Tian et al. 2018)</span>. A parallel literature on hardware security establishes that supply chains can be manipulated before delivery, through interdiction, malicious implants, and counterfeit or poisoned consumer electronics <span class="citation" data-cites="rostami2014primer swierczynski2016interdiction harrison2021pcbimplants sood2025uhstm">(Rostami et al. 2014; Swierczynski et al. 2016; Harrison et al. 2021; Sood and Zeadally 2025)</span>. Separately, studies of user behavior show that people routinely plug in USB devices of unknown provenance <span class="citation" data-cites="tischer2016users nordskov2025usbqr">(Tischer et al. 2016; Nordskov et al. 2025)</span>—and, crucially, a device the recipient deliberately purchased presents an even weaker psychological barrier than a found one. Finally, online sellers may possess enough transaction information—identity, delivery destination, order history, contact details—to distinguish recipients of interest from ordinary buyers.</p>
<p>What existing literature does not appear to substantially model is the <em>combination</em> of these conditions: seller-controlled recipient selection, malicious USB substitution, and ordinary marketplace fulfillment, composed into a single targeted delivery mechanism. The novelty of this paper lies not in malicious USB firmware, marketplace fraud, or hardware interdiction individually, but in their composition into a seller-mediated, recipient-selective delivery model with distinctive trust and detection properties.</p>
<p>The central claim can be stated in one sentence: this paper models a recipient-selective hardware supply-chain attack in which a marketplace seller uses legitimate transaction information to determine which buyers receive maliciously modified USB storage devices. Consistent with established guidance that a threat model must define the protected system, the adversary’s power, and the security properties at stake before claiming significance <span class="citation" data-cites="bau2011securitymodeling">(Bau and Mitchell 2011)</span>, the paper proceeds as follows. Section <a href="#sec:scope" data-reference-type="ref" data-reference="sec:scope">2</a> defines the actors and exclusions. Section <a href="#sec:related" data-reference-type="ref" data-reference="sec:related">3</a> situates the model against adjacent attack classes. Section <a href="#sec:model" data-reference-type="ref" data-reference="sec:model">4</a> formalizes the threat model and its assumptions. Section <a href="#sec:lifecycle" data-reference-type="ref" data-reference="sec:lifecycle">5</a> develops the seven-stage attack lifecycle. Section <a href="#sec:asymmetry" data-reference-type="ref" data-reference="sec:asymmetry">6</a> analyzes why selective targeting changes detection economics, with a simple quantitative treatment. Section <a href="#sec:trust" data-reference-type="ref" data-reference="sec:trust">7</a> examines the trust properties of the delivery channel. Section <a href="#sec:comparison" data-reference-type="ref" data-reference="sec:comparison">8</a> compares the model with adjacent attack classes, and Section <a href="#sec:variants" data-reference-type="ref" data-reference="sec:variants">9</a> develops variants. Section <a href="#sec:amazon" data-reference-type="ref" data-reference="sec:amazon">10</a> instantiates the model’s preconditions against documented Amazon fulfillment behaviour. Sections <a href="#sec:feasibility" data-reference-type="ref" data-reference="sec:feasibility">11</a> and <a href="#sec:constraints" data-reference-type="ref" data-reference="sec:constraints">12</a> assess feasibility and failure modes. Sections <a href="#sec:defenses" data-reference-type="ref" data-reference="sec:defenses">13</a> and <a href="#sec:forensics" data-reference-type="ref" data-reference="sec:forensics">14</a> map defenses and forensic implications. Sections <a href="#sec:agenda" data-reference-type="ref" data-reference="sec:agenda">15</a>–<a href="#sec:limitations" data-reference-type="ref" data-reference="sec:limitations">18</a> state the research agenda, ethical boundaries, and limitations, and Section <a href="#sec:conclusion" data-reference-type="ref" data-reference="sec:conclusion">19</a> concludes.</p>
<h2 id="sec:scope">Scope and Definitions</h2>
<p>This section prevents misreading of the claim by fixing the meaning of its central terms and stating explicitly what is excluded.</p>
<h3 id="definitions">Definitions</h3>
<p><strong>Adversarial seller.</strong> A marketplace seller, employee, supplier, fulfillment actor, or compromised seller account capable of influencing which physical device is supplied to a recipient.</p>
<p><strong>Targeted recipient.</strong> A buyer selected for malicious delivery on the basis of information available to the adversary.</p>
<p><strong>Malicious USB storage device.</strong> A device whose behavior has been deliberately modified to perform actions beyond the user’s expected storage function.</p>
<p><strong>Marketplace-mediated attack.</strong> An attack in which an otherwise legitimate commercial transaction functions as the delivery channel.</p>
<p><strong>Selective substitution.</strong> The replacement or preparation of only certain units for selected recipients, rather than contamination of the entire product population.</p>
<h3 id="exclusions">Exclusions</h3>
<p>The model does not claim, and should not be confused with, any of the following:</p>
<ul>
<li><p>random USB drops or baiting;</p></li>
<li><p>ordinary infected files on otherwise benign media;</p></li>
<li><p>counterfeit capacity fraud alone;</p></li>
<li><p>mass compromise of all units from a manufacturer;</p></li>
<li><p>generic supply-chain compromise without recipient selection;</p></li>
<li><p>attacks requiring the marketplace operator itself to be malicious.</p></li>
</ul>
<p>These exclusions protect the novelty claim: each excluded class is individually well documented, and none of them involves seller-mediated recipient selection.</p>
<h2 id="sec:related">Related Work</h2>
<p>This section organizes the adjacent literature by attack class rather than paper by paper, following the systematization style that reviews of hardware security and USB threats have found most effective <span class="citation" data-cites="rostami2014primer tian2018sok">(Rostami et al. 2014; Tian et al. 2018)</span>.</p>
<h3 id="malicious-usb-firmware-and-peripheral-reprogramming">Malicious USB Firmware and Peripheral Reprogramming</h3>
<p>Surveys of USB-based attacks document a mature landscape of firmware-level reprogramming, device-class impersonation, and trust-boundary failures in which a peripheral presents itself as a keyboard, network adapter, or composite device rather than storage <span class="citation" data-cites="nissim2017usbbased">(Nissim et al. 2017)</span>. The BadUSB family demonstrated that commodity controller firmware can be reprogrammed to emulate human-interface devices, a result later revisited and extended to Type-C connectors <span class="citation" data-cites="lu2021badusbc">(Lu et al. 2021)</span>. The SoK of Tian et al. systematizes these failures across USB versions 1 through C, arguing that the protocol’s trust-by-default design is the root enabler <span class="citation" data-cites="tian2018sok">(Tian et al. 2018)</span>. Firmware-vetting work such as FirmUSB shows that device firmware can be analyzed for malicious functionality using domain-informed symbolic execution, establishing that the technical substrate of the proposed model is real and inspectable <span class="citation" data-cites="hernandez2017firmusb">(Hernandez et al. 2017)</span>.</p>
<h3 id="host-side-usb-defenses">Host-Side USB Defenses</h3>
<p>Defenses at the host include mediation layers that reason about device capabilities before granting trust, such as GoodUSB, which enforces user expectations about device class at the operating-system level <span class="citation" data-cites="tian2015goodusb">(Tian et al. 2015)</span>, and USBCheckIn, which forces human–device interaction to defeat unattended BadUSB-style behavior <span class="citation" data-cites="griscioli2016usbcheckin">(Griscioli et al. 2016)</span>. These defenses assume the device has already arrived; they say nothing about which device arrives, or why.</p>
<h3 id="storage-device-and-firmware-layer-attacks">Storage-Device and Firmware-Layer Attacks</h3>
<p>At the storage layer, work on solid-state drives examines both forensic exposure and deliberately hardened behavior, including formally verified ransomware-resistant SSD designs <span class="citation" data-cites="tripathy2023rssdformal">(Tripathy et al. 2023)</span> and analyses of whether SSDs are a “friend or foe” to security and forensic practice <span class="citation" data-cites="srinivasan2025ssdforensics">(Srinivasan 2025)</span>. This literature establishes that storage controllers and firmware are a realistic locus of concealed behavior.</p>
<h3 id="usb-device-identification-and-provenance">USB Device Identification and Provenance</h3>
<p>Several lines of work address device authenticity directly. MAGNETO fingerprints USB devices via their magnetic emissions <span class="citation" data-cites="ibrahim2020magneto">(Ibrahim et al. 2020)</span>; Time-Print authenticates USB flash drives through timing fingerprints <span class="citation" data-cites="cronin2022timeprint">(Cronin et al. 2022)</span>; SecurityHub uses backscatter-assisted electromagnetic fingerprinting of USB peripherals on commodity hardware <span class="citation" data-cites="liao2024securityhub">(Liao et al. 2024)</span>. These techniques are candidate countermeasures to unit-level substitution and are treated as such in Section <a href="#sec:defenses" data-reference-type="ref" data-reference="sec:defenses">13</a>.</p>
<h3 id="supply-chain-and-interdiction-attacks">Supply-Chain and Interdiction Attacks</h3>
<p>Hardware-security primers and threat-model work establish that adversaries can manipulate devices at many points before delivery <span class="citation" data-cites="rostami2014primer rostami2013threatmodels hu2021hwsecurityoverview hammi2023digitalsupplychains">(Rostami et al. 2014, 2013; Hu et al. 2021; Hammi et al. 2023)</span>. Demonstrated interdiction against a high-security USB flash drive shows that physical modification of delivered storage is practical <span class="citation" data-cites="swierczynski2016interdiction">(Swierczynski et al. 2016)</span>. Surveys of PCB implants <span class="citation" data-cites="harrison2021pcbimplants">(Harrison et al. 2021)</span>, control-system hardware implants that corrupt process behavior without firmware infection <span class="citation" data-cites="zhang2024maltag">(Zhang and Zonouz 2024)</span>, APT activity built on supply-chain vulnerabilities <span class="citation" data-cites="tan2025supplychainapts">(Tan et al. 2025)</span>, and consumer-electronics supply-chain poisoning <span class="citation" data-cites="sood2025uhstm">(Sood and Zeadally 2025)</span> collectively establish the plausibility of pre-delivery manipulation. Assurance taxonomies emphasize provenance and chain of custody as the core open problems <span class="citation" data-cites="wen2025taxonomy">(Wen and Sharma 2025)</span>.</p>
<h3 id="marketplace-and-seller-side-threat-models">Marketplace and Seller-Side Threat Models</h3>
<p>Marketplace-facing security work has concentrated on counterfeit devices, fraudulent capacity, and reputation manipulation. Notably, TRIVIA visualizes reputation profiles to detect malicious sellers in electronic marketplaces <span class="citation" data-cites="sanger2016trivia">(Sänger and Pernul 2016)</span>, and consumer-electronics supply-chain analyses treat sellers and distributors as threat surfaces <span class="citation" data-cites="sood2025uhstm">(Sood and Zeadally 2025)</span>. This work treats the seller as a source of fraud against buyers generally—not as an actor who selects <em>which</em> buyer receives a modified unit.</p>
<h3 id="amazon-specific-empirical-work">Amazon-Specific Empirical Work</h3>
<p>Because Section <a href="#sec:amazon" data-reference-type="ref" data-reference="sec:amazon">10</a> instantiates the model against one platform, we surveyed literature specific to that platform. Three distinct strands exist, none of which addresses recipient-selective delivery. The first is economic: Cao, Dewan, and Lin identify deceptive counterfeit listings from public sales and review data and estimate their market impact <span class="citation" data-cites="cao2022amazoncounterfeits cao2023counterfeitdissertation">(Cao et al. 2022; Cao 2023)</span>. This strand treats counterfeiting as undifferentiated fraud against the buyer population; the identifying assumption is that all buyers of a listing are exchangeable, which is precisely the assumption the present threat model negates. The second is product-safety testing: consumer bodies have repeatedly purchased USB chargers and similar electrical goods from Amazon and other marketplaces and found non-compliant or hazardous units <span class="citation" data-cites="esf2026marketplace">(Electrical Safety First 2026)</span>. This work establishes that unsafe hardware reaches buyers through marketplace channels at measurable rates, but the hazard is a manufacturing defect distributed at random, not a payload directed at a chosen recipient. The third is device-level inspection: a small grey-literature body has examined storage devices bought through e-commerce for vendor-supplied or pre-installed malware <span class="citation" data-cites="plews2022ssdvendormalware">(Plews 2022)</span>. This is the closest existing work in method, and it is a student dissertation rather than a peer-reviewed study; we cite it as an indication that the question has been asked, not as evidence for an answer.</p>
<p>Practitioner and popular-media coverage of counterfeit or tampered peripherals purchased online is more extensive than the academic record, and we do not treat it as evidence. We note the asymmetry only because it bears on interpretation: absence of published academic work on this delivery pattern is weak evidence about its prevalence, given that the pattern would be difficult to observe with the datasets these three strands use.</p>
<h3 id="threat-modeling-method">Threat-Modeling Method</h3>
<p>Methodologically, this paper follows the threat-modeling literature’s guidance: define the system, adversary, and security properties up front <span class="citation" data-cites="bau2011securitymodeling">(Bau and Mitchell 2011)</span>; document assumptions explicitly, since implicit assumptions are a recurrent weakness of threat models in practice <span class="citation" data-cites="landuyt2022strideassumptions">(Landuyt and Joosen 2022)</span>; and map threats to requirements and countermeasures rather than stopping at scenario description. Systematic reviews caution that threat modeling remains weakly validated as a field, which informs this paper’s restraint about its own evidential status <span class="citation" data-cites="xiong2019threatmodeling tatam2021aptthreatmodeling tran2026threatmodelingeffectiveness">(Xiong and Lagerström 2019; Tatam et al. 2021; Tran et al. 2026)</span>.</p>
<h3 id="gap">Gap</h3>
<p>No identified work fully models selective recipient targeting by a marketplace seller using legitimate transaction metadata to deliver malicious USB storage devices. Existing marketplace research addresses either undifferentiated counterfeiting or physical product safety; existing USB research addresses device capability in isolation from how the device was acquired. The compositional novelty of the present model lives in this gap. We state the boundary of this claim plainly: it rests on a documented but non-exhaustive search (Section <a href="#sec:ethics" data-reference-type="ref" data-reference="sec:ethics">16</a>), and it is a claim about the published record, not about what has occurred in practice.</p>
<h2 id="sec:model">Threat Model</h2>
<h3 id="actors">Actors</h3>
<p>The model involves the following actors:</p>
<ul>
<li><p><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>A</mi><annotation encoding="application/x-tex">A</annotation></semantics></math>: the adversarial seller;</p></li>
<li><p><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>M</mi><annotation encoding="application/x-tex">M</annotation></semantics></math>: the marketplace platform;</p></li>
<li><p><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>B</mi><annotation encoding="application/x-tex">B</annotation></semantics></math>: the buyer / recipient;</p></li>
<li><p><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>D</mi><annotation encoding="application/x-tex">D</annotation></semantics></math>: the USB storage device;</p></li>
<li><p><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>H</mi><annotation encoding="application/x-tex">H</annotation></semantics></math>: the victim host system;</p></li>
<li><p><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>F</mi><annotation encoding="application/x-tex">F</annotation></semantics></math>: the fulfillment and delivery system.</p></li>
</ul>
<p>Optional additional actors include an upstream supplier <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math>, a compromised marketplace account <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>C</mi><annotation encoding="application/x-tex">C</annotation></semantics></math>, and an intermediary fulfillment actor <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>I</mi><annotation encoding="application/x-tex">I</annotation></semantics></math>; the variants in Section <a href="#sec:variants" data-reference-type="ref" data-reference="sec:variants">9</a> use these.</p>
<h3 id="adversary-capabilities">Adversary Capabilities</h3>
<p>The adversary is assumed to possess some subset of the following capabilities:</p>
<ul>
<li><p>the ability to sell or fulfill USB storage devices;</p></li>
<li><p>access to buyer/order metadata required for fulfillment;</p></li>
<li><p>the ability to identify selected recipients;</p></li>
<li><p>the ability to substitute or modify individual devices;</p></li>
<li><p>the ability to preserve sufficiently plausible packaging and product appearance;</p></li>
<li><p>the technical capability to prepare malicious devices;</p></li>
<li><p>the ability to avoid contaminating the entire inventory.</p></li>
</ul>
<p>Not every capability is required in every variant; Section <a href="#sec:feasibility" data-reference-type="ref" data-reference="sec:feasibility">11</a> separates the feasibility of each.</p>
<h3 id="explicit-non-requirements">Explicit Non-Requirements</h3>
<p>Following the principle that threat-model assumptions must be stated rather than implied <span class="citation" data-cites="landuyt2022strideassumptions">(Landuyt and Joosen 2022)</span>, the model explicitly does <em>not</em> require:</p>
<ul>
<li><p>compromise of the marketplace platform;</p></li>
<li><p>compromise of the victim before shipment;</p></li>
<li><p>malware delivered through email or messaging;</p></li>
<li><p>a malicious manufacturer;</p></li>
<li><p>mass compromise of every device;</p></li>
<li><p>recipient interaction beyond ordinary product use.</p></li>
</ul>
<h3 id="security-properties-at-stake">Security Properties at Stake</h3>
<p>The properties violated by a successful instance of the model are the integrity of the host <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>H</mi><annotation encoding="application/x-tex">H</annotation></semantics></math> (unauthorized code execution or device behavior), the confidentiality of data on <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>H</mi><annotation encoding="application/x-tex">H</annotation></semantics></math>, and the authenticity of the delivered unit <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>D</mi><annotation encoding="application/x-tex">D</annotation></semantics></math> relative to what <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>B</mi><annotation encoding="application/x-tex">B</annotation></semantics></math> believed they purchased. The marketplace’s own platform security is out of scope: the attack operates <em>through</em> legitimate platform functionality, not against it.</p>
<h2 id="sec:lifecycle">Attack Lifecycle</h2>
<p>The attack unfolds in seven stages, summarized in Fig. <a href="#fig:lifecycle" data-reference-type="ref" data-reference="fig:lifecycle">1</a>.</p>
<figure id="fig:lifecycle" data-latex-placement="t">

<figcaption>The seven-stage attack lifecycle. Dashed arrow: optional external intelligence feeding target selection.</figcaption>
</figure>
<h3 id="seller-positioning">Seller Positioning</h3>
<p>The adversary establishes or compromises a seller capable of supplying USB devices through a legitimate marketplace. This may be a storefront operated in good faith until weaponized, an account created for the purpose, or a compromised legitimate account (variant analysis in Section <a href="#sec:variants" data-reference-type="ref" data-reference="sec:variants">9</a>).</p>
<h3 id="recipient-observation">Recipient Observation</h3>
<p>The transaction exposes information necessary for commercial fulfillment. Depending on the marketplace and the seller relationship, this may include identity, delivery destination, order history, contact information, or other commercially available metadata.</p>
<h3 id="target-selection">Target Selection</h3>
<p>The adversary selects a subset of purchasers based on targeting criteria: organization, job role, geographic location, institutional affiliation, a known individual, domain or email characteristics, purchase patterns, or externally correlated open-source intelligence (OSINT).</p>
<h3 id="device-preparation">Device Preparation</h3>
<p>Only devices intended for selected recipients are modified. Potential mechanisms, kept deliberately at threat-model level rather than exploit-implementation level, include malicious controller firmware, HID emulation of the BadUSB family <span class="citation" data-cites="nissim2017usbbased lu2021badusbc">(Nissim et al. 2017; Lu et al. 2021)</span>, composite USB behavior, hidden or altered partitions, modified storage controllers, preloaded executable content, and deceptive firmware-level behavior. The technical feasibility of each mechanism class is established in the literature cited in Section <a href="#sec:related" data-reference-type="ref" data-reference="sec:related">3</a>.</p>
<h3 id="selective-fulfillment">Selective Fulfillment</h3>
<p>The prepared unit is matched to the selected order while ordinary buyers receive normal devices. This is the stage at which the attack diverges from mass compromise: allocation, not production, is the adversary’s control point.</p>
<h3 id="trusted-introduction">Trusted Introduction</h3>
<p>The target receives a product they intentionally purchased rather than an unsolicited object. This removes one of the principal behavioral barriers present in USB-drop attacks, where success depends on curiosity overcoming suspicion <span class="citation" data-cites="tischer2016users nordskov2025usbqr">(Tischer et al. 2016; Nordskov et al. 2025)</span>.</p>
<h3 id="execution">Execution</h3>
<p>The device is connected to a host system under the expectation that it behaves as ordinary removable storage. The resulting compromise path depends on the implementation and is deliberately not specified here.</p>
<h2 id="sec:asymmetry">Selective Targeting and Detection Asymmetry</h2>
<p>Selective targeting changes detection economics, and this is one of the model’s strongest structural properties.</p>
<p>Consider a seller who moves <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>=</mo><mn>10</mn><mo>,</mo><mn>000</mn></mrow><annotation encoding="application/x-tex">N = 10{,}000</annotation></semantics></math> units, of which <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>10</mn></mrow><annotation encoding="application/x-tex">k = 10</annotation></semantics></math> are malicious and <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>9</mn><mo>,</mo><mn>990</mn></mrow><annotation encoding="application/x-tex">9{,}990</annotation></semantics></math> benign, with the malicious units allocated only to selected recipients. Under random inspection of <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>n</mi><annotation encoding="application/x-tex">n</annotation></semantics></math> units, the probability of drawing at least one malicious unit is exactly</p>
<p id="eq:exact" class="math-display-block"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>P</mi><mo stretchy="false" form="prefix">(</mo><mtext mathvariant="normal">detection</mtext><mo stretchy="false" form="postfix">)</mo><mo>=</mo><mn>1</mn><mo>−</mo><mfrac><mrow><mo stretchy="true" form="prefix">(</mo><mfrac linethickness="0"><mrow><mi>N</mi><mo>−</mo><mi>k</mi></mrow><mi>n</mi></mfrac><mo stretchy="true" form="postfix">)</mo></mrow><mrow><mo stretchy="true" form="prefix">(</mo><mfrac linethickness="0"><mi>N</mi><mi>n</mi></mfrac><mo stretchy="true" form="postfix">)</mo></mrow></mfrac><mo>,</mo></mrow><annotation encoding="application/x-tex">\begin{equation}
P(\text{detection}) = 1 - \frac{\binom{N-k}{n}}{\binom{N}{n}},
\label{eq:exact}
\end{equation}</annotation></semantics></math></p>
<p>and, for large <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>N</mi><annotation encoding="application/x-tex">N</annotation></semantics></math>, approximately</p>
<p id="eq:approx" class="math-display-block"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>P</mi><mo stretchy="false" form="prefix">(</mo><mtext mathvariant="normal">detection</mtext><mo stretchy="false" form="postfix">)</mo><mo>≈</mo><mn>1</mn><mo>−</mo><msup><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><mfrac><mi>k</mi><mi>N</mi></mfrac><mo stretchy="true" form="postfix">)</mo></mrow><mi>n</mi></msup><mi>.</mi></mrow><annotation encoding="application/x-tex">\begin{equation}
P(\text{detection}) \approx 1 - \left(1 - \frac{k}{N}\right)^{n}.
\label{eq:approx}
\end{equation}</annotation></semantics></math></p>
<p>With <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>=</mo><mn>10</mn><mo>,</mo><mn>000</mn></mrow><annotation encoding="application/x-tex">N = 10{,}000</annotation></semantics></math>, <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>10</mn></mrow><annotation encoding="application/x-tex">k = 10</annotation></semantics></math>, and <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>20</mn></mrow><annotation encoding="application/x-tex">n = 20</annotation></semantics></math> inspected units, <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>P</mi><mo stretchy="false" form="prefix">(</mo><mtext mathvariant="normal">detection</mtext><mo stretchy="false" form="postfix">)</mo><mo>≈</mo><mn>1</mn><mo>−</mo><msup><mn>0.999</mn><mn>20</mn></msup><mo>≈</mo><mn>1.98</mn><mi>%</mi></mrow><annotation encoding="application/x-tex">P(\text{detection}) \approx 1 - 0.999^{20} \approx 1.98\%</annotation></semantics></math>. Table <a href="#tab:detection" data-reference-type="ref" data-reference="tab:detection">1</a> gives the approximation across plausible regimes.</p>
<table id="tab:detection">
<caption>Approximate probability that random inspection of <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>n</mi><annotation encoding="application/x-tex">n</annotation></semantics></math> units detects at least one of <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>k</mi><annotation encoding="application/x-tex">k</annotation></semantics></math> malicious units among <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>=</mo><mn>10</mn><mo>,</mo><mn>000</mn></mrow><annotation encoding="application/x-tex">N = 10{,}000</annotation></semantics></math> sold (Eq. <a href="#eq:approx" data-reference-type="ref" data-reference="eq:approx">2</a>).</caption>
<thead>
<tr>
<th>Malicious units <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>k</mi><annotation encoding="application/x-tex">k</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>10</mn></mrow><annotation encoding="application/x-tex">n=10</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>20</mn></mrow><annotation encoding="application/x-tex">n=20</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>100</mn></mrow><annotation encoding="application/x-tex">n=100</annotation></semantics></math></th>
</tr>
</thead>
<tbody>
<tr>
<td>1</td>
<td>0.10%</td>
<td>0.20%</td>
<td>1.00%</td>
</tr>
<tr>
<td>10</td>
<td>1.00%</td>
<td>1.98%</td>
<td>9.52%</td>
</tr>
<tr>
<td>50</td>
<td>4.89%</td>
<td>9.54%</td>
<td>39.42%</td>
</tr>
</tbody>
</table>
<p>The consequences compound. Random product testing overwhelmingly samples benign units; ordinary reviews remain positive; return and refund statistics appear normal; investigators may struggle to reproduce reported behavior from another purchased unit; marketplace-wide testing can falsely suggest the product is clean; and the seller preserves commercial legitimacy throughout. Assessments of real-world hardware security attacks emphasize exactly this dependence of detection on environment, sampling, and human factors rather than on the technical primitive alone <span class="citation" data-cites="maragkou2025pains">(Maragkou et al. 2025)</span>.</p>
<figure id="fig:asymmetry" data-latex-placement="t">

<figcaption>Sampling asymmetry: rarity of malicious units turns ordinary quality assurance into false reassurance.</figcaption>
</figure>
<p>This asymmetry, illustrated in Fig. <a href="#fig:asymmetry" data-reference-type="ref" data-reference="fig:asymmetry">2</a>, quantitatively explains why selective compromise is harder to validate than mass contamination: the same marketplace quality-assurance apparatus that credibly detects population-level fraud is nearly blind to rare, recipient-directed modification.</p>
<h2 id="sec:trust">Trust and Social-Engineering Properties</h2>
<p>The attack does not primarily persuade the victim through a message. The persuasion chain is instead:</p>
<blockquote>
<p>commercial transaction <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mo>→</mo><annotation encoding="application/x-tex">\rightarrow</annotation></semantics></math> product legitimacy <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mo>→</mo><annotation encoding="application/x-tex">\rightarrow</annotation></semantics></math> expectation of normal functionality <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mo>→</mo><annotation encoding="application/x-tex">\rightarrow</annotation></semantics></math> reduced suspicion <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mo>→</mo><annotation encoding="application/x-tex">\rightarrow</annotation></semantics></math> device insertion.</p>
</blockquote>
<p>The delivery mechanism exploits institutionalized trust in ordinary commercial acquisition. We prefer the analytical term <em>transaction-mediated trust exploitation</em>: “social engineering” invites reviewers to expect interpersonal manipulation, whereas the mechanism here is structural—trust is conferred by the transaction itself, not extracted by a pretext. This contrasts directly with USB baiting, where the victim must decide to pick up and insert an object of unknown origin <span class="citation" data-cites="tischer2016users nordskov2025usbqr">(Tischer et al. 2016; Nordskov et al. 2025)</span>; the marketplace-mediated victim has already decided, paid, and waited for delivery.</p>
<h2 id="sec:comparison">Comparison With Adjacent Attack Classes</h2>
<p>Table <a href="#tab:comparison" data-reference-type="ref" data-reference="tab:comparison">2</a> compares the proposed model against the five closest attack classes across seven dimensions.</p>
<div id="tab:comparison" class="table-wide">
<table>
<thead>
<tr>
<th>Attack class</th>
<th>Target selection</th>
<th>Delivery mechanism</th>
<th>Victim intent</th>
<th>Device modification</th>
<th>Seller knowledge</th>
<th>Detection profile</th>
</tr>
</thead>
<tbody>
<tr>
<td>USB baiting / drops <span class="citation" data-cites="tischer2016users nordskov2025usbqr">(Tischer et al. 2016; Nordskov et al. 2025)</span></td>
<td>None; opportunistic</td>
<td>Physical placement</td>
<td>Curiosity-driven insertion</td>
<td>Pre-prepared media</td>
<td>None</td>
<td>Behavioral studies; moderate awareness</td>
</tr>
<tr>
<td>BadUSB-class malicious peripherals <span class="citation" data-cites="nissim2017usbbased lu2021badusbc">(Nissim et al. 2017; Lu et al. 2021)</span></td>
<td>Usually none</td>
<td>Varies; often baiting or resale</td>
<td>Varies</td>
<td>Firmware reprogramming</td>
<td>Varies</td>
<td>Host-side defenses exist</td>
</tr>
<tr>
<td>Mass malicious peripheral distribution</td>
<td>Population-level</td>
<td>Retail/wholesale channel</td>
<td>Intentional purchase</td>
<td>All or many units</td>
<td>Aggregate only</td>
<td>Detectable by random sampling</td>
</tr>
<tr>
<td>Hardware interdiction <span class="citation" data-cites="swierczynski2016interdiction">(Swierczynski et al. 2016)</span></td>
<td>Selected, by state actor</td>
<td>Shipment interception</td>
<td>Intentional purchase</td>
<td>Post-production modification</td>
<td>Shipping data only</td>
<td>Rare, high-skill forensics</td>
</tr>
<tr>
<td>Counterfeit / capacity fraud <span class="citation" data-cites="sood2025uhstm">(Sood and Zeadally 2025)</span></td>
<td>None; economic</td>
<td>Marketplace, broadly</td>
<td>Intentional purchase</td>
<td>Capacity/spec deception</td>
<td>Aggregate sales data</td>
<td>Detectable by testing and reviews</td>
</tr>
<tr>
<td><strong>Marketplace-mediated selective compromise (this work)</strong></td>
<td><strong>Selected before shipment</strong></td>
<td><strong>Legitimate marketplace order</strong></td>
<td><strong>Intentional purchase</strong></td>
<td><strong>Only selected units</strong></td>
<td><strong>Recipient-level transaction data</strong></td>
<td><strong>Sampling-blind (Sec. <a href="#sec:asymmetry" data-reference-type="ref" data-reference="sec:asymmetry">6</a>)</strong></td>
</tr>
</tbody>
</table>
</div>
<p>The proposed model differs visibly from every row on the conjunction of four properties: the target is selected before shipment; the victim intentionally purchases the device; the seller controls allocation; and only selected units are malicious. That four-part conjunction is the cleanest formulation of the novelty claim.</p>
<h2 id="sec:variants">Attack Variants</h2>
<p>The model admits several variants, none of which are claimed to have been observed.</p>
<h3 id="malicious-seller-variant">Malicious Seller Variant</h3>
<p>The seller intentionally operates the campaign, controlling listing, fulfillment, and device preparation end to end.</p>
<h3 id="compromised-seller-variant">Compromised Seller Variant</h3>
<p>An attacker compromises a legitimate seller’s account or fulfillment workflow, borrowing the seller’s reputation and transaction visibility.</p>
<h3 id="upstream-supplier-variant">Upstream Supplier Variant</h3>
<p>A supplier <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>S</mi><annotation encoding="application/x-tex">S</annotation></semantics></math> provides modified units only when instructed, leaving the seller’s own handling apparently clean.</p>
<h3 id="fulfillment-interdiction-variant">Fulfillment-Interdiction Variant</h3>
<p>Modification occurs between seller dispatch and recipient delivery, through an intermediary <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>I</mi><annotation encoding="application/x-tex">I</annotation></semantics></math>; this variant approaches classical interdiction <span class="citation" data-cites="swierczynski2016interdiction">(Swierczynski et al. 2016)</span> but retains recipient selection via marketplace metadata.</p>
<h3 id="high-value-recipient-variant">High-Value Recipient Variant</h3>
<p>Only recipients matching specific institutional or occupational characteristics are targeted, concentrating cost on the smallest plausible <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>k</mi><annotation encoding="application/x-tex">k</annotation></semantics></math>.</p>
<h3 id="opportunistic-intelligence-variant">Opportunistic Intelligence Variant</h3>
<p>The seller correlates order information with external OSINT before deciding whether to modify a device, making targeting decisions continuously rather than according to a fixed list.</p>
<h2 id="sec:amazon">Marketplace Instantiation: Amazon</h2>
<p>The threat model in Section <a href="#sec:model" data-reference-type="ref" data-reference="sec:model">4</a> depends on two preconditions holding <em>simultaneously</em> on a real platform: (P1) the seller can observe recipient-identifying information before dispatch, and (P2) the seller controls which physical unit reaches a given order. Rather than assume these, we instantiate them against documented behaviour of a single large marketplace, Amazon, using publicly available seller and developer documentation. Amazon is chosen because its fulfillment options are documented at the level of individual orders and units, and because it operates both a seller-shipped and a platform-shipped model, which lets the two preconditions be compared within one platform rather than across incomparable ones.</p>
<h3 id="precondition-p1-recipient-visibility">Precondition P1: Recipient Visibility</h3>
<p>For merchant-fulfilled (MFN/FBM) orders, Amazon discloses recipient-identifying fields to the seller as an operational necessity: the seller must physically address the parcel. Amazon’s Selling Partner API documents buyer and recipient personally identifiable information — buyer name, buyer email, and the recipient delivery address including name, address lines, postal code, and phone — as retrievable for merchant-fulfilled orders in <code>UNSHIPPED</code>, <code>PARTIALLY_SHIPPED</code>, or <code>SHIPPED</code> status <span class="citation" data-cites="amazon_spapi_pii">(Amazon Services LLC 2026a)</span>. Equivalent fields are exposed to non-API sellers through merchant order reports <span class="citation" data-cites="amazon_fbm_order_reports">(Amazon Services LLC 2026c)</span>. Two properties matter for the threat model. First, the disclosure occurs in the <code>UNSHIPPED</code> state, that is, <em>before</em> the seller commits a physical unit to the order — the ordering required by stage 3 (target selection) preceding stage 5 (selective fulfillment) of the lifecycle in Section <a href="#sec:lifecycle" data-reference-type="ref" data-reference="sec:lifecycle">5</a>. Second, the fields are person-level rather than aggregate, so recipient selection does not require any external correlation step, although OSINT enrichment remains available as in the opportunistic variant.</p>
<p>We note explicitly what this evidence does and does not establish. It establishes that P1 holds by design for a documented, legitimate seller workflow. It does not establish that any seller has used it adversarially, and Amazon restricts and audits PII access through role-based authorization and restricted data tokens <span class="citation" data-cites="amazon_spapi_pii">(Amazon Services LLC 2026a)</span>; those controls govern who may retrieve the data, not what a seller already authorized to ship the order may infer from it.</p>
<h3 id="precondition-p2-unit-level-control">Precondition P2: Unit-Level Control</h3>
<p>Under merchant fulfillment the seller picks, packs, and dispatches the specific physical unit, so P2 holds trivially: the mapping from order to unit is chosen by the seller. Under Fulfillment by Amazon (FBA) the mapping is chosen by the platform. Historically, Amazon further weakened seller-to-unit binding through <em>commingling</em>, in which orders were satisfied from the nearest matching manufacturer-barcoded unit in the network irrespective of which seller had supplied it. Amazon announced the end of commingling for inventory shipped on or after 31 March 2026, together with revised manufacturer-barcode eligibility <span class="citation" data-cites="amazon_commingling_2026">(Amazon Services LLC 2026b)</span>.</p>
<p>This produces a three-way distinction that the general threat model cannot express and that we therefore state as a platform-specific result:</p>
<ul>
<li><p><strong>Merchant-fulfilled:</strong> P1 and P2 both hold. The full lifecycle of Section <a href="#sec:lifecycle" data-reference-type="ref" data-reference="sec:lifecycle">5</a> is instantiable without any platform compromise.</p></li>
<li><p><strong>FBA, commingled (pre-2026):</strong> P2 fails for targeting but the same property degrades defence: a modified unit entering the pool could reach an arbitrary buyer, which converts a targeted attack into an untargeted one and simultaneously destroys unit-level attribution during investigation.</p></li>
<li><p><strong>FBA, post-commingling:</strong> P2 still fails for the seller — Amazon assigns the unit — but unit-to-seller attribution improves, which is a forensic gain relevant to Section <a href="#sec:forensics" data-reference-type="ref" data-reference="sec:forensics">14</a> rather than an attack-surface change.</p></li>
</ul>
<h3 id="consequences-for-the-threat-model">Consequences for the Threat Model</h3>
<p>Three consequences follow. First, the attack surface described in this paper is a property of <em>seller-shipped</em> marketplace transactions specifically, not of marketplaces in general; platform-shipped fulfillment breaks the conjunction of P1 and P2 and should be treated as a mitigating structural control rather than an incidental logistics choice. Second, the sampling-asymmetry argument of Section <a href="#sec:asymmetry" data-reference-type="ref" data-reference="sec:asymmetry">6</a> applies to the merchant-fulfilled population only, which is the population over which <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>n</mi><annotation encoding="application/x-tex">n</annotation></semantics></math> should be defined. Third, the end of commingling changes the forensic picture without changing the adversary’s capability under merchant fulfillment, so it should not be read as a mitigation of this threat.</p>
<p>We do not claim these preconditions are unique to Amazon; documentation for other marketplaces was not examined here, and Section <a href="#sec:agenda" data-reference-type="ref" data-reference="sec:agenda">15</a> states the corresponding cross-platform question (RQ1) as open. We also do not claim any observed instance. The contribution of this section is narrower and, we argue, the minimum required for the paper’s central claim to be more than hypothetical: at least one marketplace at global scale documents, as normal operation, the simultaneous availability of both preconditions to an ordinary seller account.</p>
<h2 id="sec:feasibility">Feasibility Analysis</h2>
<p>Feasibility must be assessed component by component; “technically possible” does not entail “operationally real.”</p>
<h3 id="technical-feasibility">Technical Feasibility</h3>
<p>Can malicious USB hardware and firmware exist? The literature answers plainly in the affirmative: firmware reprogramming, HID emulation, and concealed storage behavior are all demonstrated <span class="citation" data-cites="nissim2017usbbased lu2021badusbc hernandez2017firmusb tripathy2023rssdformal">(Nissim et al. 2017; Lu et al. 2021; Hernandez et al. 2017; Tripathy et al. 2023)</span>.</p>
<h3 id="logistical-feasibility">Logistical Feasibility</h3>
<p>Can a seller selectively assign units to orders? This depends on the fulfillment model. Seller-fulfilled channels preserve unit-level control; platform-operated fulfillment centers may not. This is an empirical question the present corpus cannot answer (see RQ1, Section <a href="#sec:agenda" data-reference-type="ref" data-reference="sec:agenda">15</a>).</p>
<h3 id="information-feasibility">Information Feasibility</h3>
<p>Does the adversary obtain enough information to distinguish recipients? This is platform-dependent. Seller-visible metadata varies across marketplaces and has changed over time; quantifying it is a research question (RQ2), not an assumption this paper makes silently.</p>
<h3 id="economic-feasibility">Economic Feasibility</h3>
<p>Can selective modification remain affordable? Because only <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>≪</mo><mi>N</mi></mrow><annotation encoding="application/x-tex">k \ll N</annotation></semantics></math> units are modified, per-campaign cost scales with the number of targets rather than the sales volume, making selective modification much more plausible than mass modification for high-value targets.</p>
<h3 id="operational-feasibility">Operational Feasibility</h3>
<p>Can modified units be delivered without visibly disrupting normal commerce? This is scenario-dependent and interacts with the constraints of Section <a href="#sec:constraints" data-reference-type="ref" data-reference="sec:constraints">12</a>.</p>
<h2 id="sec:constraints">Constraints and Failure Modes</h2>
<p>Credibility requires stating what breaks the attack:</p>
<ul>
<li><p>marketplace fulfillment may conceal buyer information from sellers;</p></li>
<li><p>fulfillment centers may prevent per-order device control;</p></li>
<li><p>device tampering may alter packaging or serial numbers;</p></li>
<li><p>endpoint controls may detect HID-emulation behavior <span class="citation" data-cites="tian2015goodusb griscioli2016usbcheckin">(Tian et al. 2015; Griscioli et al. 2016)</span>;</p></li>
<li><p>firmware modification may require specific, non-universal hardware;</p></li>
<li><p>corporate environments may prohibit removable media outright;</p></li>
<li><p>forensic inspection may identify anomalies <span class="citation" data-cites="srinivasan2025ssdforensics">(Srinivasan 2025)</span>;</p></li>
<li><p>seller targeting information may be insufficient for confident selection;</p></li>
<li><p>logistics create attribution and exposure risk for the adversary.</p></li>
</ul>
<p>Each constraint maps to at least one defensive lever in Section <a href="#sec:defenses" data-reference-type="ref" data-reference="sec:defenses">13</a>.</p>
<h2 id="sec:defenses">Detection and Defensive Implications</h2>
<p>Defenses must map to stages of the lifecycle; Table <a href="#tab:defenses" data-reference-type="ref" data-reference="tab:defenses">2</a> gives the mapping.</p>
<table id="tab:defenses">
<caption>Defensive interventions mapped to attack-lifecycle stages.</caption>
<thead>
<tr>
<th>Lifecycle stage</th>
<th>Defensive intervention</th>
</tr>
</thead>
<tbody>
<tr>
<td>Seller positioning</td>
<td>Vendor vetting; malicious-seller reputation analytics <span class="citation" data-cites="sanger2016trivia">(Sänger and Pernul 2016)</span></td>
</tr>
<tr>
<td>Recipient observation</td>
<td>Minimize seller-visible metadata at platform level</td>
</tr>
<tr>
<td>Target selection</td>
<td>(Platform-side) anomaly detection on seller behavior</td>
</tr>
<tr>
<td>Device preparation</td>
<td>Hardware provenance; firmware attestation <span class="citation" data-cites="hernandez2017firmusb">(Hernandez et al. 2017)</span></td>
</tr>
<tr>
<td>Selective fulfillment</td>
<td>Tamper-evident chain of custody <span class="citation" data-cites="wen2025taxonomy">(Wen and Sharma 2025)</span></td>
</tr>
<tr>
<td>Device arrival</td>
<td>Quarantine and controlled inspection of sourced peripherals</td>
</tr>
<tr>
<td>First connection</td>
<td>USB device authorization and class enforcement <span class="citation" data-cites="tian2015goodusb griscioli2016usbcheckin">(Tian et al. 2015; Griscioli et al. 2016)</span></td>
</tr>
<tr>
<td>Runtime</td>
<td>Endpoint monitoring of device behavior</td>
</tr>
<tr>
<td>Investigation</td>
<td>Preserve the exact suspect unit (Sec. <a href="#sec:forensics" data-reference-type="ref" data-reference="sec:forensics">14</a>)</td>
</tr>
</tbody>
</table>
<p>Provenance and authenticity mechanisms—magnetic-emission fingerprinting <span class="citation" data-cites="ibrahim2020magneto">(Ibrahim et al. 2020)</span>, timing fingerprints <span class="citation" data-cites="cronin2022timeprint">(Cronin et al. 2022)</span>, and electromagnetic fingerprinting <span class="citation" data-cites="liao2024securityhub">(Liao et al. 2024)</span>—are particularly relevant to unit-level modification, because they authenticate <em>this physical unit</em> rather than the product line.</p>
<p>One recommendation follows directly from the model and deserves emphasis: <strong>do not validate a suspected selectively compromised product by purchasing another unit and concluding the first was benign if the second behaves normally.</strong> Under selective allocation, the replacement unit is benign by construction; a clean second unit is evidence of nothing.</p>
<h2 id="sec:forensics">Implications for Incident Response and Forensics</h2>
<p>If selective targeting is possible, incident-response methodology changes. Investigators should preserve: the physical device and its packaging; serial numbers; seller identity, listing ID, and order ID; shipment metadata; purchase timestamp and fulfillment pathway; firmware and controller identifiers; host logs and USB enumeration records; the filesystem image; and device descriptors.</p>
<p>Comparison should then proceed along four axes: the suspect device against a same-model control device, a same-seller device, and a same-batch device. This is materially stronger than generic advice to “scan the USB,” and it aligns with forensic analyses showing that storage-device behavior must be interpreted at the controller and firmware layer, not only the file layer <span class="citation" data-cites="srinivasan2025ssdforensics">(Srinivasan 2025)</span>. The comparison design must respect Section <a href="#sec:defenses" data-reference-type="ref" data-reference="sec:defenses">13</a>’s warning: a same-seller unit purchased <em>after</em> suspicion is not a valid control, because the adversary allocates by recipient.</p>
<h2 id="sec:agenda">Research Agenda</h2>
<p>Because this paper is theoretical, its empirical contribution is a set of testable questions:</p>
<ul>
<li><p><strong>RQ1.</strong> Under which marketplace fulfillment models can sellers distinguish or selectively allocate devices to recipients?</p></li>
<li><p><strong>RQ2.</strong> How much recipient information is exposed to third-party sellers across major marketplaces?</p></li>
<li><p><strong>RQ3.</strong> What proportion of commodity USB devices permit controller or firmware modification?</p></li>
<li><p><strong>RQ4.</strong> Can selective malicious allocation evade conventional sampling-based marketplace testing at realistic <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mi>/</mi><mi>N</mi></mrow><annotation encoding="application/x-tex">k/N</annotation></semantics></math> ratios?</p></li>
<li><p><strong>RQ5.</strong> Which device-provenance mechanisms reliably detect unit-level modification in practice <span class="citation" data-cites="ibrahim2020magneto cronin2022timeprint liao2024securityhub">(Ibrahim et al. 2020; Cronin et al. 2022; Liao et al. 2024)</span>?</p></li>
<li><p><strong>RQ6.</strong> How should incident-response methodology change when malicious hardware distribution may be recipient-selective?</p></li>
</ul>
<h2 id="sec:ethics">Ethical and Methodological Boundaries</h2>
<p>This work involved: no live malicious devices shipped; no targeting of real individuals; no marketplace abuse; no exploit deployment. The analysis is theoretical, based on existing technical literature and documented supply-chain mechanisms. If benign marketplace experiments are performed in future work, they will be described separately with appropriate ethical review.</p>
<p>For transparency about the literature basis, the related-work claims rest on keyword searches of Google Scholar, the ACM Digital Library, IEEE Xplore, and general web indices conducted in September 2026, combined with backward snowballing from the retrieved USB-security and threat-modeling works. Search terms combined USB, storage device, firmware, and supply chain with marketplace, e-commerce, seller, counterfeit, and interdiction. The search was exploratory rather than systematic: it followed no registered protocol, applied no duplicate screening or risk-of-bias instrument, was conducted by a single author, and was restricted to English-language sources. Claims of the form “no identified work” should be read against that limitation. The Amazon documentation cited in Section <a href="#sec:amazon" data-reference-type="ref" data-reference="sec:amazon">10</a> was retrieved directly from Amazon’s public seller and developer documentation on 8 September 2026; no seller account, API credential, or non-public interface was used.</p>
<h2 id="sec:discussion">Discussion</h2>
<p>The deeper contribution of the model is not merely another USB attack. It is the observation that the seller possesses both <em>delivery control</em> and <em>recipient information</em>. Most hardware-security models focus on the first <span class="citation" data-cites="rostami2014primer harrison2021pcbimplants">(Rostami et al. 2014; Harrison et al. 2021)</span>; most social-engineering models focus on the second <span class="citation" data-cites="tischer2016users">(Tischer et al. 2016)</span>. The proposed attack combines them, and that combination is what produces the detection asymmetry of Section <a href="#sec:asymmetry" data-reference-type="ref" data-reference="sec:asymmetry">6</a>: delivery control permits allocation, recipient information directs it, and rarity defeats sampling.</p>
<p>The model also generalizes. USB storage is the concrete instance developed here because the technical literature is mature, but the same structure applies to any commodity peripheral for which seller-mediated allocation, recipient metadata, and modifiable device behavior coincide.</p>
<h2 id="sec:limitations">Limitations</h2>
<p>This is a theoretical model. No demonstrated real-world campaign of this exact form is claimed. Platform-specific seller visibility varies and is not measured here; technical implementation varies by device; fulfillment arrangements can restrict selective allocation; and the cost and operational complexity of selective campaigns are not empirically measured. Threat-modeling research as a field remains weakly validated <span class="citation" data-cites="xiong2019threatmodeling tatam2021aptthreatmodeling tran2026threatmodelingeffectiveness">(Xiong and Lagerström 2019; Tatam et al. 2021; Tran et al. 2026)</span>, and this paper deliberately does not claim more evidence than it has. Finally, the related-work corpus is limited to the sources identified during preparation; the gap claim of Section <a href="#sec:related" data-reference-type="ref" data-reference="sec:related">3</a> is a claim about that corpus, not a proof of universal absence.</p>
<h2 id="sec:conclusion">Conclusion</h2>
<p>The contribution of this paper is not the claim that malicious USB devices exist, nor that supply chains can be compromised—both are established. The contribution is a threat model showing how marketplace seller position, recipient information, selective device preparation, and ordinary commercial trust can be combined into a targeted hardware-delivery mechanism whose detection characteristics differ materially from mass compromise and conventional USB baiting. The model makes no claim of an observed campaign; it identifies enabling conditions, quantifies a detection asymmetry that protects the adversary, maps defenses to attack stages, and states the empirical questions on which its real-world significance depends.</p>
<h2 id="references">References</h2>
<div id="refs" class="references csl-bib-body hanging-indent" role="list">
<div id="ref-amazon_spapi_pii" class="csl-entry" role="listitem">
Amazon Services LLC. 2026a. <em>Access Orders <span>PII</span> — <span>Selling Partner API</span> Documentation</em>. <a href="https://developer-docs.amazon.com/sp-api/docs/access-orders-pii" class="uri">Https://developer-docs.amazon.com/sp-api/docs/access-orders-pii</a>.
</div>
<div id="ref-amazon_commingling_2026" class="csl-entry" role="listitem">
Amazon Services LLC. 2026b. <em>Commingling Practices Will End Effective March 31, 2026 — <span>Amazon Seller</span> Forums Announcement</em>. <a href="https://sellercentral.amazon.com/seller-forums/discussions/t/06778c12-539e-478a-8f67-00592c4c5cca" class="uri">Https://sellercentral.amazon.com/seller-forums/discussions/t/06778c12-539e-478a-8f67-00592c4c5cca</a>.
</div>
<div id="ref-amazon_fbm_order_reports" class="csl-entry" role="listitem">
Amazon Services LLC. 2026c. <em><span>FBM</span> Order Reports — <span>Amazon Seller Central</span> Help</em>. <a href="https://sellercentral.amazon.com/help/hub/reference/external/G651" class="uri">Https://sellercentral.amazon.com/help/hub/reference/external/G651</a>.
</div>
<div id="ref-bau2011securitymodeling" class="csl-entry" role="listitem">
Bau, J., and J. C. Mitchell. 2011. <span>“Security Modeling and Analysis.”</span> <em>IEEE Security &amp; Privacy</em> 9 (3): 18–25. <a href="https://doi.org/10.1109/MSP.2011.2">https://doi.org/10.1109/MSP.2011.2</a>.
</div>
<div id="ref-cao2023counterfeitdissertation" class="csl-entry" role="listitem">
Cao, Ziyi. 2023. <span>“An Empirical Examination of Deceptive Counterfeiting Activities in Electronic Markets.”</span> PhD thesis, University of California, Irvine.
</div>
<div id="ref-cao2022amazoncounterfeits" class="csl-entry" role="listitem">
Cao, Ziyi, Sanjeev Dewan, and Jinan Lin. 2022. <em>Identification and Impact of Online Deceptive Counterfeit Products: Evidence from <span>Amazon</span></em>. Platform Strategy Research Symposium, Boston University; also SSRN Working Paper 4398423. <a href="https://doi.org/10.2139/ssrn.4398423">https://doi.org/10.2139/ssrn.4398423</a>.
</div>
<div id="ref-cronin2022timeprint" class="csl-entry" role="listitem">
Cronin, Patrick, Xing Gao, Haining Wang, and Chase Cotton. 2022. <span>“Time-Print: Authenticating USB Flash Drives with Novel Timing Fingerprints.”</span> <em>2022 IEEE Symposium on Security and Privacy (SP)</em>, 1002–17. <a href="https://doi.org/10.1109/SP46214.2022.9833595">https://doi.org/10.1109/SP46214.2022.9833595</a>.
</div>
<div id="ref-esf2026marketplace" class="csl-entry" role="listitem">
Electrical Safety First. 2026. <em>Online Marketplace Research: Summary Report</em>. Electrical Safety First.
</div>
<div id="ref-griscioli2016usbcheckin" class="csl-entry" role="listitem">
Griscioli, F., M. Pizzonia, and M. Sacchetti. 2016. <span>“USBCheckIn: Preventing BadUSB Attacks by Forcing Human-Device Interaction.”</span> <em>2016 14th Annual Conference on Privacy, Security and Trust (PST)</em>, 493–96. <a href="https://doi.org/10.1109/PST.2016.7907004">https://doi.org/10.1109/PST.2016.7907004</a>.
</div>
<div id="ref-hammi2023digitalsupplychains" class="csl-entry" role="listitem">
Hammi, B., S. Zeadally, and J. Nebhen. 2023. <span>“Security Threats, Countermeasures, and Challenges of Digital Supply Chains.”</span> <em>ACM Computing Surveys</em> 55 (14s): 1–40. <a href="https://doi.org/10.1145/3588999">https://doi.org/10.1145/3588999</a>.
</div>
<div id="ref-harrison2021pcbimplants" class="csl-entry" role="listitem">
Harrison, Jacob, Navid Asadizanjani, and M. Tehranipoor. 2021. <span>“On Malicious Implants in PCBs throughout the Supply Chain.”</span> <em>Integration</em> 79: 12–22. <a href="https://doi.org/10.1016/j.vlsi.2021.03.002">https://doi.org/10.1016/j.vlsi.2021.03.002</a>.
</div>
<div id="ref-hernandez2017firmusb" class="csl-entry" role="listitem">
Hernandez, Grant, Farhaan Fowze, D. Tian, Tuba Yavuz, and Kevin R. B. Butler. 2017. <span>“FirmUSB: Vetting USB Device Firmware Using Domain-Informed Symbolic Execution.”</span> <em>Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security</em>, 2245–62. <a href="https://doi.org/10.1145/3133956.3134050">https://doi.org/10.1145/3133956.3134050</a>.
</div>
<div id="ref-hu2021hwsecurityoverview" class="csl-entry" role="listitem">
Hu, W., C.-H. Chang, A. Sengupta, S. Bhunia, R. Kastner, and H. Li. 2021. <span>“An Overview of Hardware Security and Trust: Threats, Countermeasures, and Design Tools.”</span> <em>IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems</em> 40 (6): 1010–38. <a href="https://doi.org/10.1109/TCAD.2020.3047976">https://doi.org/10.1109/TCAD.2020.3047976</a>.
</div>
<div id="ref-ibrahim2020magneto" class="csl-entry" role="listitem">
Ibrahim, Omar A., Savio Sciancalepore, Gabriele Oligeri, and Roberto Di Pietro. 2020. <span>“MAGNETO.”</span> <em>ACM Transactions on Embedded Computing Systems</em> 20 (1): 1–26. <a href="https://doi.org/10.1145/3422308">https://doi.org/10.1145/3422308</a>.
</div>
<div id="ref-landuyt2022strideassumptions" class="csl-entry" role="listitem">
Landuyt, D., and W. Joosen. 2022. <span>“A Descriptive Study of Assumptions in STRIDE Security Threat Modeling.”</span> <em>Software and Systems Modeling</em> 21 (6): 2311–28. <a href="https://doi.org/10.1007/s10270-021-00941-7">https://doi.org/10.1007/s10270-021-00941-7</a>.
</div>
<div id="ref-liao2024securityhub" class="csl-entry" role="listitem">
Liao, Si, Huangxun Chen, and Zhice Yang. 2024. <span>“SecurityHub: Electromagnetic Fingerprinting USB Peripherals Using Backscatter-Assisted Commodity Hardware.”</span> <em>2024 Annual Computer Security Applications Conference (ACSAC)</em>, 425–38. <a href="https://doi.org/10.1109/ACSAC63791.2024.00046">https://doi.org/10.1109/ACSAC63791.2024.00046</a>.
</div>
<div id="ref-lu2021badusbc" class="csl-entry" role="listitem">
Lu, Hongyi, Yechang Wu, Shuqing Li, You Lin, Chaozu Zhang, and Fengwei Zhang. 2021. <span>“BADUSB-c: Revisiting BadUSB with Type-c.”</span> <em>2021 IEEE Security and Privacy Workshops (SPW)</em>, 327–38. <a href="https://doi.org/10.1109/SPW53761.2021.00053">https://doi.org/10.1109/SPW53761.2021.00053</a>.
</div>
<div id="ref-maragkou2025pains" class="csl-entry" role="listitem">
Maragkou, Sofia, Lukas Rappel, Hendrik Dettmer, Thilo Sauter, and Axel Jantsch. 2025. <span>“The Pains of Hardware Security: An Assessment Model of Real-World Hardware Security Attacks.”</span> <em>IEEE Open Journal of the Industrial Electronics Society</em> 6: 603–17. <a href="https://doi.org/10.1109/OJIES.2025.3561675">https://doi.org/10.1109/OJIES.2025.3561675</a>.
</div>
<div id="ref-nissim2017usbbased" class="csl-entry" role="listitem">
Nissim, N., Ran Yahalom, and Y. Elovici. 2017. <span>“USB-Based Attacks.”</span> <em>Computers &amp; Security</em> 70: 675–88. <a href="https://doi.org/10.1016/j.cose.2017.08.002">https://doi.org/10.1016/j.cose.2017.08.002</a>.
</div>
<div id="ref-nordskov2025usbqr" class="csl-entry" role="listitem">
Nordskov, Johannes, Tyge Tiessen, and Emmanouil Vasilomanolakis. 2025. <span>“Is This Your USB? No, but Check This QR Code for a Free Meal! Assessing Awareness against Dropped USBs and Malicious QR Codes.”</span> <em>2025 IEEE European Symposium on Security and Privacy Workshops (EuroS&amp;PW)</em>, 90–102. <a href="https://doi.org/10.1109/EuroSPW67616.2025.00016">https://doi.org/10.1109/EuroSPW67616.2025.00016</a>.
</div>
<div id="ref-plews2022ssdvendormalware" class="csl-entry" role="listitem">
Plews, Helen. 2022. <span>“Is Vendor Malware Present in Solid State Storage Devices Available through e-Commerce?”</span> Master’s thesis, Solent University Southampton.
</div>
<div id="ref-rostami2014primer" class="csl-entry" role="listitem">
Rostami, M., F. Koushanfar, and R. Karri. 2014. <span>“A Primer on Hardware Security: Models, Methods, and Metrics.”</span> <em>Proceedings of the IEEE</em> 102 (8): 1283–95. <a href="https://doi.org/10.1109/JPROC.2014.2335155">https://doi.org/10.1109/JPROC.2014.2335155</a>.
</div>
<div id="ref-rostami2013threatmodels" class="csl-entry" role="listitem">
Rostami, M., F. Koushanfar, J. Rajendran, and R. Karri. 2013. <span>“Hardware Security: Threat Models and Metrics.”</span> <em>2013 IEEE/ACM International Conference on Computer-Aided Design (ICCAD)</em>, 819–23. <a href="https://doi.org/10.1109/ICCAD.2013.6691207">https://doi.org/10.1109/ICCAD.2013.6691207</a>.
</div>
<div id="ref-sanger2016trivia" class="csl-entry" role="listitem">
Sänger, J., and G. Pernul. 2016. <span>“TRIVIA: Visualizing Reputation Profiles to Detect Malicious Sellers in Electronic Marketplaces.”</span> <em>Journal of Trust Management</em> 3 (1): 5. <a href="https://doi.org/10.1186/s40493-016-0026-8">https://doi.org/10.1186/s40493-016-0026-8</a>.
</div>
<div id="ref-sood2025uhstm" class="csl-entry" role="listitem">
Sood, Aditya K., and S. Zeadally. 2025. <span>“Consumer Electronics Supply Chain Poisoning: Anatomizing the Unified Hardware and Software Threat Model and Countermeasures.”</span> <em>Information Security Journal: A Global Perspective</em> 35 (2): 251–60. <a href="https://doi.org/10.1080/19393555.2025.2477483">https://doi.org/10.1080/19393555.2025.2477483</a>.
</div>
<div id="ref-srinivasan2025ssdforensics" class="csl-entry" role="listitem">
Srinivasan, Avinash. 2025. <span>“Security and Forensics: Is Solid State Drive a Friend or a Foe?”</span> <em>Proceedings of the International Symposium on Memory Systems</em>, 148–58. <a href="https://doi.org/10.1145/3767110.3767138">https://doi.org/10.1145/3767110.3767138</a>.
</div>
<div id="ref-swierczynski2016interdiction" class="csl-entry" role="listitem">
Swierczynski, Pawel, Marc Fyrbiak, Philipp Koppe, Amir Moradi, and Christof Paar. 2016. <span>“Interdiction in Practice: Hardware Trojan against a High-Security USB Flash Drive.”</span> <em>Journal of Cryptographic Engineering</em> 7 (3): 199–211. <a href="https://doi.org/10.1007/s13389-016-0132-7">https://doi.org/10.1007/s13389-016-0132-7</a>.
</div>
<div id="ref-tan2025supplychainapts" class="csl-entry" role="listitem">
Tan, Zhuoran, S. Parambath, Christos Anagnostopoulos, Jeremy Singer, and A. Marnerides. 2025. <span>“Advanced Persistent Threats Based on Supply Chain Vulnerabilities: Challenges, Solutions, and Future Directions.”</span> <em>IEEE Internet of Things Journal</em> 12 (6): 6371–95. <a href="https://doi.org/10.1109/JIOT.2025.3528744">https://doi.org/10.1109/JIOT.2025.3528744</a>.
</div>
<div id="ref-tatam2021aptthreatmodeling" class="csl-entry" role="listitem">
Tatam, M., B. Shanmugam, S. Azam, and K. Kannoorpatti. 2021. <span>“A Review of Threat Modelling Approaches for APT-Style Attacks.”</span> <em>Heliyon</em> 7 (1): e05969. <a href="https://doi.org/10.1016/j.heliyon.2021.e05969">https://doi.org/10.1016/j.heliyon.2021.e05969</a>.
</div>
<div id="ref-tian2015goodusb" class="csl-entry" role="listitem">
Tian, Jing, Adam Bates, and Kevin R. B. Butler. 2015. <span>“Defending against Malicious USB Firmware with GoodUSB.”</span> <em>Proceedings of the 31st Annual Computer Security Applications Conference</em>, 261–70. <a href="https://doi.org/10.1145/2818000.2818040">https://doi.org/10.1145/2818000.2818040</a>.
</div>
<div id="ref-tian2018sok" class="csl-entry" role="listitem">
Tian, Jing, N. Scaife, D. Kumar, M. Bailey, A. Bates, and Kevin R. B. Butler. 2018. <span>“SoK: <span>‘Plug &amp; Pray’</span> Today – Understanding USB Insecurity in Versions 1 through c.”</span> <em>2018 IEEE Symposium on Security and Privacy (SP)</em>, 1032–47. <a href="https://doi.org/10.1109/SP.2018.00037">https://doi.org/10.1109/SP.2018.00037</a>.
</div>
<div id="ref-tischer2016users" class="csl-entry" role="listitem">
Tischer, M., Zakir Durumeric, S. Foster, et al. 2016. <span>“Users Really Do Plug in USB Drives They Find.”</span> <em>2016 IEEE Symposium on Security and Privacy (SP)</em>, 306–19. <a href="https://doi.org/10.1109/SP.2016.26">https://doi.org/10.1109/SP.2016.26</a>.
</div>
<div id="ref-tran2026threatmodelingeffectiveness" class="csl-entry" role="listitem">
Tran, A.-D., S. Verreydt, K. Yskout, and W. Joosen. 2026. <span>“A Multivocal Literature Review on the Effectiveness of Security Threat Modeling.”</span> <em>IEEE Transactions on Software Engineering</em> 52 (4): 1352–70. <a href="https://doi.org/10.1109/TSE.2026.3662996">https://doi.org/10.1109/TSE.2026.3662996</a>.
</div>
<div id="ref-tripathy2023rssdformal" class="csl-entry" role="listitem">
Tripathy, S., Debiprasanna Sahoo, M. Satpathy, and M. Mutyam. 2023. <span>“Formal Modeling and Verification of Security Properties of a Ransomware-Resistant SSD.”</span> <em>IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems</em> 42 (8): 2766–70. <a href="https://doi.org/10.1109/TCAD.2022.3229596">https://doi.org/10.1109/TCAD.2022.3229596</a>.
</div>
<div id="ref-wen2025taxonomy" class="csl-entry" role="listitem">
Wen, S.-F., and A. Sharma. 2025. <span>“A Unified, Threat-Validated Taxonomy for Hardware Security Assurance.”</span> <em>Journal of Cybersecurity and Privacy</em> 5 (4): 86. <a href="https://doi.org/10.3390/jcp5040086">https://doi.org/10.3390/jcp5040086</a>.
</div>
<div id="ref-xiong2019threatmodeling" class="csl-entry" role="listitem">
Xiong, Wenjun, and Robert Lagerström. 2019. <span>“Threat Modeling – a Systematic Literature Review.”</span> <em>Computers &amp; Security</em> 84: 53–69. <a href="https://doi.org/10.1016/j.cose.2019.03.010">https://doi.org/10.1016/j.cose.2019.03.010</a>.
</div>
<div id="ref-zhang2024maltag" class="csl-entry" role="listitem">
Zhang, Mingbo, and Saman A. Zonouz. 2024. <span>“Control Corruption without Firmware Infection: Stealthy Supply-Chain Attacks via PLC Hardware Implants.”</span> <em>2024 ACM/IEEE 15th International Conference on Cyber-Physical Systems (ICCPS)</em>, 247–58. <a href="https://doi.org/10.1109/ICCPS61052.2024.00029">https://doi.org/10.1109/ICCPS61052.2024.00029</a>.
</div>
</div>
