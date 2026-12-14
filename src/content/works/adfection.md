---

slug: "adfection"
title: "AdFection: Zero-Click Mercenary Spyware via Targeted Advertising"
subtitle: "Open-Source Cyber Threat Intelligence Briefing"
route: "/intelligence-osint/adfection/"
format: "Intelligence & OSINT"
subjects:
  - "Cybersecurity & AI"
  - "Intelligence & OSINT"
date: "2026-10-20"
date_display: "October 2026"
status_label: "Open-source cyber threat intelligence briefing"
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
source_path: "AdFection - Zero-Click Mercenary Spyware via Targeted Advertising - Intelligence Briefing.md"
source_sha256: "ec9a76a44850e2cfa5807ccd72a8f23f903e0eca9fb2e6c4eae84f6fd81b388c"
word_count: 5058
summary: "Open-source cyber threat intelligence briefing analyzing Citizen Lab Report No. 195 on the AdFection ad-tech pipeline turning targeted mobile advertising into a zero-click mercenary spyware delivery chain."
related:
  - "/intelligence-osint/artex/"
  - "/publications/selective-usb-supply-chain-compromise/"
personal_contact_substituted: false
editorial_notes: "Converted directly from editable Markdown (SHA-256 ec9a76a44850)."
is_flagship: false
---
> **Editorial Note**
>
> **Classification: Open-Source Intelligence Briefing**
> Based exclusively on publicly available, peer-reviewed, and independently verified sources. All claims are inline-cited. Last updated: October 26, 2026.

## Executive Summary

On 15 October 2026, the Citizen Lab at the University of Toronto's Munk School published Report No. 195, providing the first-ever public technical confirmation that mercenary spyware has been delivered to real target devices through ordinary online advertisements, with zero interaction required from the victim.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

The technique, named **AdFection** by researchers, weaponises the global programmatic advertising infrastructure to silently install full-device surveillance implants on phones and computers of journalists, dissidents, government officials, and employees of media organisations, NATO agencies, semiconductor firms, and technology companies.2(https://www.theregister.com/security/2026/10/15/spyware-vendors-found-a-way-to-make-targeted-ads-even-worse/)

The confirmed perpetrator is **Discover-Tech**, an Israeli advertising company that Citizen Lab characterises as a front organisation serving as a structural bridge between mercenary spyware vendors and the global advertising ecosystem.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/) The spyware deployed in the confirmed infections was **Candiru** (now rebranded as Integrity Labs), an Israeli firm previously sanctioned by the United States government.3(https://www.bleepingcomputer.com/news/security/zero-click-attacks-used-targeted-ads-to-deliver-candiru-spyware/) The report was co-timed with a parallel technical investigation by ad-security firm **Confiant**.4(https://blog.confiant.com/p/adint-weaponized-ad-tech-for-zero-click-spyware-and-mass-identity-vacuuming)

---

## Part I: The Mercenary Spyware Industry -- Background

### 1.1 What Is Mercenary Spyware?

Mercenary spyware, also called commercial surveillance software or private-sector offensive cyber tools, refers to hacking tools developed by private companies and licensed exclusively to government clients. Unlike criminal malware or state-developed tools, mercenary spyware is sold as a commercial product with a price list, a customer support desk, and, in some cases, terms of service that nominally restrict misuse.5(https://www.kaspersky.com/blog/commercial-spyware/50813)

Once installed on a target device, a full-capability implant such as Candiru or Pegasus can:

- Extract all stored data: messages, emails, contacts, photos, documents
- Activate the microphone and camera silently and in real time
- Track precise GPS location continuously
- Read encrypted communications by capturing them before encryption or after decryption (defeating end-to-end encryption)
- Exfiltrate passwords and authentication credentials
- Operate with kernel-level privileges, surviving device reboots in some configurations6(https://www.microsoft.com/en-us/security/blog/2021/07/15/protecting-customers-from-a-private-sector-offensive-actor-using-0-day-exploits-and-devilstongue-malware/)

The industry's key vendors, all identified in peer-reviewed research and government sanctions records, include:

| Vendor | Country | Flagship Product | Status |
| --- | --- | --- | --- |
| NSO Group | Israel | Pegasus | US-sanctioned (2021) |
| Candiru / Integrity Labs | Israel | DevilsTongue / Sherlock | US-sanctioned (2021) |
| Intellexa / Cytrox | Cyprus / Greece | Predator / Alien | US-sanctioned (2023) |
| Paragon Solutions | Israel | Graphite | Under investigation (2025--2026) |
| DSIRF | Austria | Subzero | Microsoft-attributed (2022) |
| Bindecy | Israel | Archer / Cupid | Identified in this report |
| Intelos | Israel | AdHoc / Havoc | Identified in this report |

### 1.2 The Evolution of Infection Vectors

The history of mercenary spyware delivery is a history of progressively eliminating the requirement for victim action.

**2016 -- One-Click (Link-Based):** The earliest confirmed Pegasus version required the victim to click a malicious link, typically delivered by SMS or messaging app. Clicking opened a browser page that triggered an exploit chain.5(https://www.kaspersky.com/blog/commercial-spyware/50813)

**2019--2021 -- Zero-Click via Messaging Protocols:** Researchers at Citizen Lab and Amnesty International documented Pegasus exploiting zero-day vulnerabilities in Apple iMessage and WhatsApp. A specially crafted message, invisible to the user, arrived in the app and caused the device to execute attacker-controlled code before the message was even opened. NSO Group's KISMET exploit (2020) and FORCEDENTRY (2021) followed this model.7(https://citizenlab.ca/wp-content/uploads/2025/12/Report_155-catalangate_012023_.pdf)

**2022--2023 -- Network Injection:** Intellexa's Predator spyware incorporated network interception capabilities. An operator with privileged access to a mobile carrier's infrastructure could redirect a target's unencrypted HTTP traffic to a Predator infection server -- effectively a zero-click attack for anyone whose carrier was compromised.8(https://securitylab.amnesty.org/latest/2023/10/technical-deep-dive-into-intellexa-alliance-surveillance-products/)

**Late 2025 -- Ad-Delivered (Aladdin, Documented):** Amnesty International analysed leaked internal Intellexa documents (the "Intellexa Leaks") and established that the company had developed a capability called **Aladdin**, which could deliver Predator via malicious advertisements. Simply viewing the advertisement was sufficient to trigger infection.9(https://securitylab.amnesty.org/latest/2025/12/intellexa-leaks-predator-spyware-operations-exposed/) Aladdin was documented from internal materials; it had not yet been confirmed in live attacks.

**October 2026 -- Ad-Delivered (AdFection, Confirmed in the Wild):** Citizen Lab's AdFection report moved the state of knowledge from documented capability to confirmed, technically verified, live infections. This is the present threat level.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

---

## Part II: AdFection -- Technical Architecture

### 2.1 The Programmatic Advertising Ecosystem as an Attack Surface

Every time a user loads a webpage or opens an app that carries advertisements, a real-time auction called **Real-Time Bidding (RTB)** occurs. RTB auctions are conducted by ad exchanges -- platforms operated by companies including Google, Yandex, and others -- and run in milliseconds, completing before the page finishes loading.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

The auction operates as follows:

1. The app or website publisher includes code from a **Supply-Side Platform (SSP)** in their software.
2. When a user loads the page, the SSP code broadcasts a **bid request** to multiple ad exchanges. This request carries the user's mobile advertising ID (or cookie), their IP address, device characteristics, and sometimes precise location.
3. Advertisers bidding through a **Demand-Side Platform (DSP)** examine the bid request and submit bids within milliseconds.
4. The winning advertiser's creative (image, video, or HTML/JavaScript code) is delivered to the user's device and rendered.

The critical vulnerability is in step 4: **the winning ad's creative can contain arbitrary JavaScript code that executes on the user's device within the app or browser**, often with access to the device's advertising identifiers and network context. This is by design -- it enables tracking, analytics, and click measurement. It also enables exploitation.10(https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2024/12/unpacking-real-time-bidding-through-ftcs-case-on-mobilewalla)

### 2.2 How Discover-Tech Built AdFection

Citizen Lab's investigation establishes the following technical architecture for Discover-Tech's AdFection operation:1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

**Step 1 -- Gaining legitimate access to ad ecosystems.** Discover-Tech registered as an approved advertising vendor with Google and the Internet Advertising Bureau (IAB) Europe. The company appeared on certified vendor lists from 2020 through 2026 -- specifically on Google's "Ad Manager Certified External Vendors", "Ad Technology Partners", and "Ads Personalization Providers" lists, and on IAB Europe's Global Vendor List for its Transparency & Consent Framework (TCF). This legitimacy allowed its ads to circulate through major ad exchanges without triggering vendor-level blocks.

**Step 2 -- Purchasing ad inventory at scale.** Discover-Tech, operating through a Demand-Side Platform called **MyDSP**, bid on ad slots across the RTB ecosystem. Between March and June 2026 alone, researchers traced approximately **3.77 billion bid attempts** by Discover-Tech, winning **442 million auctions**. During this period, its ads appeared across **120,768 unique websites** and **75,373 Android and iOS apps** -- including properties belonging to BBC, New York Times, Duolingo, Badoo, and Grindr. Confiant independently estimated Discover-Tech's traffic at approximately **10 million ads per day**.4(https://blog.confiant.com/p/adint-weaponized-ad-tech-for-zero-click-spyware-and-mass-identity-vacuuming)

**Step 3 -- Embedding NOAS server callback tags.** A large proportion of Discover-Tech ads contained a JavaScript `<script>` tag pointing to what Citizen Lab calls a **NOAS server** (also called a "getAd server"). When the ad rendered on a user's device, it silently sent the user's advertising identifier (cookie ID on browsers, mobile advertising ID on apps) and source IP address back to Discover-Tech's NOAS server. Citizen Lab found that at least **718,748,885 impressions** contained NOAS tags directed at Discover-Tech/Candiru infrastructure during the studied period.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

**Step 4 -- Selective targeting via the Controlium platform.** Discover-Tech operates a proprietary platform called **Controlium**, which functions as a command-and-control dashboard for spyware customers. Controlium allows operators to:

- Input specific advertising IDs (iOS IDFA, Android GAID), cookie IDs, Beeswax user IDs, or MyDSP user IDs corresponding to target individuals
- De-anonymize users by correlating advertising identifiers with phone numbers
- Fingerprint device operating system, browser version, and patch level
- Create "tags" linking ad creatives to NOAS servers via a Tag Generator module
- Select DSP for delivery (MyDSP via Google, MyDSP via Yandex, Beeswax, or Eskimi)
- Configure "Ad URL OpSec" to encrypt the target's IP address into infection links, enabling secure handoff verification

Citizen Lab found Controlium's login portal accessible without full authentication due to a broken authentication implementation (the platform ignored JWT tokens and derived session state from a secret key published in the frontend source code). This allowed researchers to download user login records and reconstruct customer activity.11(https://techcrunch.com/2026/10/15/citizen-lab-says-governments-are-abusing-online-ads-to-hack-people-with-zero-click-spyware)

**Step 5 -- Conditional exploit delivery.** When a device's advertising identifier matched a target in Controlium, the NOAS server returned a JavaScript payload containing the next stage of the attack -- typically a browser or WebKit exploit chain leading to the installation of the Candiru implant. For all other devices (non-targets), the NOAS server returned a zero-byte response. This selectivity served a dual purpose: it protected operational security and minimised the risk of detection by ad platform auditing systems. This is why Discover-Tech's ads were not detected by third-party ad-verification scanning services for six years.12(https://cyberscoop.com/adfection-zero-click-spyware-discover-tech/)

**Step 6 -- Infection chain.** Network logs provided by Al Jazeera to Citizen Lab showed the following confirmed sequence on compromised devices:13(https://cyberinsider.com/online-ads-infected-targets-with-candiru-spyware-in-zero-click-attacks)

1. Device loads a webpage or app containing a Discover-Tech ad
2. Ad renders; NOAS server is contacted and returns exploit JavaScript
3. Device contacts Candiru **validation servers** (Fingerprint C1)
4. Device contacts Candiru **command-and-control (C2) servers**
5. Candiru implant (DevilsTongue or successor) is installed and begins exfiltration

### 2.3 The DARK CARTOGRAPHER Sub-Operation

Citizen Lab identified a separate threat actor, named **DARK CARTOGRAPHER**, using Discover-Tech's infrastructure for a distinct but related operation. DARK CARTOGRAPHER exploits the well-known **WebRTC IP Leak** vulnerability and widespread problems in so-called **"zero-click login"** protocols across mobile carriers -- specifically the practice where carriers inject a subscriber's phone number (MSISDN) in so-called HTTP header enrichment protocols such as `X-MSISDN` into unencrypted HTTP requests -- to link mobile advertising IDs with real phone numbers, mass-deanonymizing internet users at scale.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

Key findings on DARK CARTOGRAPHER:

- The operation has been exploiting MSISDN leaks across numerous mobile carriers since **at least 2019**
- It uses Discover-Tech ads and a number of additional vendors (beyond MyDSP)
- DARK CARTOGRAPHER's infrastructure links to both a mercenary ADINT vendor and a U.S.-based entity
- Citizen Lab has notified affected mobile carriers; disclosure is in progress
- **A separate forthcoming Citizen Lab report** will detail the technical analysis and attribution of these attacks

The result is a mass de-anonymisation capability: millions of individuals who believed their mobile advertising identifier was pseudonymous have had that identifier permanently linked to their real phone number without their knowledge.

---

## Part III: The Targets and the Scale

### 3.1 Confirmed Infections -- Al Jazeera

Citizen Lab's primary confirmed victim set is **Al Jazeera Media Network**, the Qatari state-funded international news broadcaster. At least **45 Windows devices** belonging to Al Jazeera staff were infected with Candiru spyware between 2024 and 2025 via AdFection. Al Jazeera's IT team first noticed unusual patterns on journalists' devices in 2024 and approached Citizen Lab to investigate. Al Jazeera provided network logs enabling forensic reconstruction of the infection chain.2(https://www.theregister.com/security/2026/10/15/spyware-vendors-found-a-way-to-make-targeted-ads-even-worse/)

This is not Al Jazeera's first documented encounter with mercenary spyware. In 2020, Citizen Lab reported that Al Jazeera journalists' iPhones had been hacked using Pegasus via an iMessage zero-click exploit attributed to the NSO Group. The 2024--2025 Candiru infections represent a continuation of sustained targeting of the broadcaster.6(https://www.microsoft.com/en-us/security/blog/2021/07/15/protecting-customers-from-a-private-sector-offensive-actor-using-0-day-exploits-and-devilstongue-malware/)

### 3.2 Identified Target: Saudi Ministry of Foreign Affairs

One confirmed Candiru infection link published on VirusTotal bore a Discover-Tech "Ad URL OpSec" parameter. Citizen Lab's analysis of Controlium's Ad URL OpSec Decoder showed the encrypted `?q=` parameter decrypts to an IP address registered at the **Saudi Ministry of Foreign Affairs**, identifying that organisation as a potential target of Candiru spyware via Discover-Tech ads.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/) The opsec parameter is assessed to have been included to enable secure handoff: the attacker could compare the IP in the infection link against the target's actual IP to ensure the link was not silently redirected by a researcher.

### 3.3 Potential Exposure at Scale -- Sensitive Networks

The scale of Discover-Tech's advertising operation implies a vastly larger pool of potential targets subjected to at minimum fingerprinting and profiling, even where full infection was not triggered. The following categories of sensitive network are confirmed in Discover-Tech's MyDSP impression data (note: Beeswax and Eskimi data was not available to researchers, meaning actual exposure is likely broader):1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)4(https://blog.confiant.com/p/adint-weaponized-ad-tech-for-zero-click-spyware-and-mass-identity-vacuuming)

**Multilateral and security organisations:**

- NATO
- United Nations
- European Parliament, European Commission, Council of the EU General Secretariat
- International Atomic Energy Agency (IAEA)
- International Criminal Court (ICC)

**Government networks (confirmed impressions in the following countries):** Armenia (including the Office of the Prime Minister), Australia, Azerbaijan, Bhutan, Brazil, Czechia, Denmark, Indonesia, Israel, Italy, Kosovo, Libya, Malaysia, Mexico, Montenegro, Norway, Pakistan, Russia, Somalia, Sweden, Thailand, United Arab Emirates, United States (American Samoa), Uruguay. Impressions included networks of election oversight bodies in Armenia, Indonesia, and Mexico.

**Nordic critical infrastructure cluster (detailed):**

- **Norway:** Stortinget (legislature), the Norwegian Digital Agency, Norwegian Communications Authority, state IT networks, Norwegian Police, serious crime units (Kripos), and county/municipal networks near key military installations (Alta, Harstad, Nordland)
- **Sweden:** Swedish Armed Forces, Svenska Kraftnat (national grid), Vattenfall AB (state power), Netnod AB (national internet exchange), Saab (defence), Volvo Group, Chalmers University of Technology, Verket for Innovationssystem, Sveriges Meteorologiska och Hydrologiska Institut
- **Denmark:** Banedanmark (national rail), Post Danmark, Forskningsnettet (research network), KMD A/S, Vestas Wind Systems, Ørsted, Grundfos, Den Danske Bank, Copenhagen Airports

**Semiconductor and technology companies:** Intel (most impressions), NVIDIA, Sandisk, Texas Instruments, Broadcom, Micron Technology, ARM, IMEC, Apple, Microsoft, Motorola

**Defence-sector entities:** Raytheon (US), Elbit Systems (Israel), Westinghouse Electric Company (US, nuclear sector), Australian Synchrotron, Australian Nuclear Science and Technology Organisation

**Other government networks confirmed by Confiant:**

- US Department of Defense
- Dutch Ministry of Economic Affairs
- Estonia's Information System Authority (RIA)
- Spain's Ministry for Digital Transformation and Civil Service
- Multiple government entities in Israel

**Global media networks:** Citizen Lab identified media network impressions in Australia (3 institutions), Denmark (3), France (1), Mexico (2), Israel (3), Italy (2), Norway (2), Sweden (3), and several unnamed international media services under ongoing investigation.

Citizen Lab estimates that between **hundreds of thousands and millions of devices** were directed to Discover-Tech/Candiru servers via the NOAS callback mechanism, constituting at minimum a mass reconnaissance operation.3(https://www.bleepingcomputer.com/news/security/zero-click-attacks-used-targeted-ads-to-deliver-candiru-spyware/)

---

## Part IV: The Spyware -- Candiru (Integrity Labs)

### 4.1 Corporate and Regulatory History

Candiru was founded in Israel and has operated under multiple names to obscure its corporate identity. The company was renamed **Integrity Labs** following its designation on the US Department of Commerce Entity List in November 2021, which prohibited US companies from exporting technology to it without a licence.3(https://www.bleepingcomputer.com/news/security/zero-click-attacks-used-targeted-ads-to-deliver-candiru-spyware/)

The US government stated in its designation that Candiru had supplied spyware to foreign governments who used it to target journalists, academics, activists, and embassy workers.7(https://citizenlab.ca/wp-content/uploads/2025/12/Report_155-catalangate_012023_.pdf)

### 4.2 Technical Capabilities -- DevilsTongue

Microsoft, in collaboration with Citizen Lab, published a detailed technical analysis of Candiru's Windows implant, **DevilsTongue**, in July 2021. Key findings from Microsoft's Security Response Center:6(https://www.microsoft.com/en-us/security/blog/2021/07/15/protecting-customers-from-a-private-sector-offensive-actor-using-0-day-exploits-and-devilstongue-malware/)

- Written in C and C++ as a complex, multi-threaded modular implant
- Both user-mode and kernel-mode components (kernel access enables persistence across reboots and evasion of user-space security tools)
- PDB paths and PE timestamps scrubbed; strings and configurations encrypted; unique hash per deployed sample (making signature-based detection ineffective)
- Configuration and tasking data stored separately from the malware binary, complicating forensic analysis
- Capabilities include: file exfiltration, keystroke logging, credential theft, microphone and camera access, browser cookie theft, screenshot capture, and contact/message exfiltration
- Used at least two Windows zero-day vulnerabilities at the time of initial analysis

### 4.3 Attribution of the AdFection Infections

Al Jazeera isolated a Windows DLL file from one of the compromised devices. The sample contains hardcoded C2 servers matching Fingerprint C1. Attribution to Candiru is based on:1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

- Infrastructure overlaps (IP address and CNAME records) with previously confirmed Candiru servers, including those publicly attributed by Sekoia
- Code overlaps with the Candiru attack chain documented in Citizen Lab's 2021 report
- The sample has been assessed as a newer version of the Candiru attack chain
- The sample is publicly available on VirusTotal

### 4.4 Known Prior Deployments

- **CatalanGate (2017--2021):** Candiru was used alongside Pegasus in a campaign targeting at least 65 Catalan politicians, lawyers, civil society figures, and European Parliament members. Citizen Lab documented Candiru infections via Chrome and Safari browser exploits.7(https://citizenlab.ca/wp-content/uploads/2025/12/Report_155-catalangate_012023_.pdf)
- **Al Jazeera (2024--2025):** The AdFection campaign documented in the October 2026 Citizen Lab report.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

---

## Part V: Discover-Tech's Corporate Network and the Spyware Industry

### 5.1 Discover-Tech Ltd -- Corporate Structure

Discover-Tech Ltd was registered in Israel in **March 2020**. Its initial director and sole shareholder was **Dekel Boni**, who is listed as the company's CEO and has a background in digital advertising (previously at Digital Turbine and Taptica). Within two months of incorporation, **Eric Banoun** joined Discover-Tech's board of directors.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

From April 2020, shareholders included Boni, **Guy Lants** (Director of Product), **Yaniv Basil** (Chief Technology Officer, 2020--2023), **Zfanya Leib**, **Sergei Bartashevich**, and **Chaia Services Ltd** (registered in the British Virgin Islands). Eric Banoun left the board in January 2025; Chaia Services ceased to be a shareholder in March 2026. As of July 2026, Discover-Tech is directed by Boni and owned by Boni, Basil, and Lants.

### 5.2 Eric Banoun and the Intellexa Connection

Eric Banoun is a major figure in the Israeli surveillance technology industry. He co-founded **Circles** (a close NSO Group affiliate) and **Senpai Technologies** (part of the Intellexa consortium). Banoun was also listed as a director of the US-based **Chaia Services Tech LLC** (dissolved 2025).

Citizen Lab notes that a Haaretz investigation reported that one of the BVI Chaia Services Ltd's directors was **Sara Hamou**, who managed Intellexa's corporate network and was sentenced to eight years in prison (pending appeal) by a Greek court for her role in the Predatorgate scandal.

On the basis of these links to Banoun and Chaia Services Ltd, Citizen Lab concludes that Discover-Tech was **linked to the spyware industry for almost six years** from the date of its incorporation.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

### 5.3 Intelos -- Mercenary ADINT Vendor

**Intelos** is an Israeli ADINT (Advertising Intelligence) vendor, first reported by Intelligence Online and Haaretz in 2023. Citizen Lab confirmed Intelos as a Controlium customer via user login analysis and infrastructure overlaps.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

Key facts established by Citizen Lab:

- **Founder/Director:** Eric Banoun (shareholder since Intelos Ltd's registration in 2018 to present; also a former director of Discover-Tech, confirming a direct personal and corporate link)
- Other shareholders include Senpai co-founder Roy Shloman, Thai businessman Charoenrath Vilailuck, and SAR Investments International Ltd (Liechtenstein)
- **Products:** AdHoc (ADINT surveillance system based on ad data) and Havoc (includes AdHoc logo; presented to an Egyptian customer; connected to a UK firm that sold an unnamed cyber system to an unnamed country for approximately $42 million over three years)
- Intelos' website describes monitoring "worldwide digital signals, actions, and preferences", "subtle changes in behaviour", processing 16 billion "daily data sets" across 50 countries; "Nexus AI" product described as mapping "behavioural clusters" and detecting "relationships"
- Technology was reportedly offered to Israel's Shin Bet and sold in Thailand
- Discover-Tech's domain `discover-tech[.]io` and Intelos' `intelos[.]io` were published by the same entity until at least February 2026

**Tekma DMP** (`tekma-dmp[.]ai`): a related entity sharing near-identical promotional language with Intelos and claiming access to 3.5 billion devices. Technical analysis shows that `intelos[.]io`, `tekma-dmp[.]ai`, `discover-tech[.]io`, and `www.partners.akedo[.]gg` were published by a single entity between 2024 and 2026. Tekma is based in Dubai with regional offices in Greece, Cyprus, and Spain.

### 5.4 Bindecy -- Zero-Click Mobile Exploit Firm

**Bindecy** is described by Israeli media as "one of Israel's lesser known spyware firms" that "develops and sells digital surveillance tools to states" with a focus on zero-click mobile exploits. Citizen Lab identified Bindecy as a Controlium customer via user login analysis.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

Key facts:

- **Products:** Archer and Cupid (identified from infrastructure; `archer.westeurope.cloudapp.azure[.]com` and certificates issued by "cupid-ca" are attributed to Bindecy)
- Associated infrastructure includes: `beachvibesnow[.]com`, `enjoymultiplecats[.]com`, `icecreamtester[.]com`, `pickarest[.]com`, `infoanalytics[.]live`, `bd-mainserver.herokuapp[.]com`; distinctive speedtest page on port 8443 without TLS used as fingerprint
- Some Bindecy domain names were registered in the name of **Moveo Group**, an Israeli software company
- Identified operator locations: Belgium, Germany, Norway, Portugal, Sweden, Singapore, Spain
- A customer appears to be using Bindecy's spyware in **Mexico and Colombia** (operator location unconfirmed)
- Bindecy did not respond to Citizen Lab's request for comment

### 5.5 Origins of Discover-Tech's MyDSP Platform

Discover-Tech's ad delivery infrastructure has a traceable provenance:1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

- **2016:** MyDSP launched by Israeli adtech firm **Matomy**
- **2018:** MyDSP connected to Matomy's MobFox subsidiary; same year, Matomy sold MyDSP to the Cypriot firm **Marketcom Technologies Ltd**
- **Later:** MyDSP became part of **Glispa** (German adtech firm), then passed to a company called **RelevanTech**
- **2020:** Discover-Tech Ltd incorporated; confirmed that Discover-Tech Ltd acquired `mydsp[.]io` and `mtrtb[.]com` from MarketDSP/Marketcom at some point

This history explains how an Israeli surveillance company acquired a legitimate, working DSP infrastructure with existing connections to major ad exchanges -- rather than building one from scratch.

---

## Part VI: Industry and Regulatory Response

### 6.1 Advertising Platform Actions

Following Citizen Lab's coordinated disclosure prior to publication, the following entities took action:3(https://www.bleepingcomputer.com/news/security/zero-click-attacks-used-targeted-ads-to-deliver-candiru-spyware/)

- **Google:** Suspended Discover-Tech from its Global Vendor List and deployed Safe Browsing protections against associated domains; terminated access to its advertising exchanges
- **IAB Europe:** Removed Discover-Tech from its certified Global Vendor List
- **Beeswax (FreeWheel / Comcast):** Disconnected Discover-Tech
- **Vungle (Liftoff):** Took action to remove Discover-Tech
- **Eskimi:** Took action to remove Discover-Tech; confirmed in a formal response to Citizen Lab that Discover-Tech had been a self-service advertiser on Eskimi's DSP since 202214(https://citizenlab.ca/wp-content/uploads/2026/10/Eskimi-Response-to-Request-for-Comment.pdf)
- **Xandr (Microsoft):** Identified in infrastructure analysis as connected
- **Sunteng:** Connected via MyDSP; status at time of publication unclear
- **Yandex:** Did not respond to Citizen Lab/Reuters requests for comment; status unclear

Several other ad vendors involved in Discover-Tech's operations did not respond to Citizen Lab's requests for comment within the disclosure timeline.

### 6.2 Why Detection Took Six Years

Citizen Lab and Confiant identify the specific mechanism that enabled Discover-Tech to operate undetected from 2020 to 2026:4(https://blog.confiant.com/p/adint-weaponized-ad-tech-for-zero-click-spyware-and-mass-identity-vacuuming)12(https://cyberscoop.com/adfection-zero-click-spyware-discover-tech/)

- NOAS server callbacks returned **different code depending on the viewer and targeting**: zero bytes for non-targets, exploit payload only for matched targets. Standard third-party ad-verification scanners never triggered the malicious path because their IP addresses and advertising identifiers did not match any target.
- Discover-Tech maintained **legitimate certified-vendor status** throughout the operation, placing it above the threshold of suspicion for routine platform auditing.

### 6.3 Structural Critique of the Ad Ecosystem

Citizen Lab and Confiant argue that AdFection reflects **structural flaws** in the programmatic advertising system:12(https://cyberscoop.com/adfection-zero-click-spyware-discover-tech/)

1. **Vendor certification fails as a security control.** Discover-Tech maintained certified-vendor status with Google and IAB Europe for six years while conducting this operation. Certification processes are not designed to detect or prevent intelligence-grade abuse.
2. **RTB bid data constitutes mass surveillance infrastructure.** The bid request data broadcast in every auction -- containing device IDs, IP addresses, location, and app context -- is accessible to any approved bidder. This data can be aggregated and sold to ADINT platforms used by law enforcement and intelligence agencies, without additional court process.10(https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2024/12/unpacking-real-time-bidding-through-ftcs-case-on-mobilewalla)
3. **Third-party JavaScript execution within ads is architecturally irresponsible.** The fact that ad creatives can execute arbitrary JavaScript on a user's device -- code from parties entirely unknown to the publisher or the user -- is the root technical cause of AdFection.
4. **The GDPR consent framework was weaponised.** Discover-Tech leveraged the European GDPR's TCF consent mechanisms to target users inside the European Union, meaning European privacy regulation intended to protect users provided an operational channel for spyware delivery.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)

---

## Part VII: Technical Indicators of Compromise (IOCs)

The following indicators are drawn from Citizen Lab Report 195 and the Confiant parallel investigation.1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)4(https://blog.confiant.com/p/adint-weaponized-ad-tech-for-zero-click-spyware-and-mass-identity-vacuuming)

### Candiru Spyware Sample

| Type | Value |
| --- | --- |
| SHA-256 | `255869de85e2a171993fc5eb8a556d873a1b8966e040f6f55926f2fa2d595cc8` |
| File type | Windows DLL |
| Availability | VirusTotal (public) |

### Discover-Tech / Controlium Domains

| Domain | Purpose |
| --- | --- |
| `mtrtb[.]com` | Primary Discover-Tech/MyDSP domain |
| `noas.mtrtb[.]com` | NOAS getAd server |
| `infinoas.mtrtb[.]com` | NOAS getAd server (alternate) |
| `ppv2.mtrtb[.]com` | NOAS getAd server (alternate) |
| `tracker.mtrtb[.]com` | Impression tracker |
| `druid.mtrtb[.]com` | Bidding data (MyDSP, connected to Google/Yandex/Vungle/Sunteng) |
| `cn.druid.mtrtb[.]com` | Bidding data (additional, connected to Sunteng) |
| `dtech.adtimizer[.]co` | Creative tag host |
| `powerium[.]net` | Controlium/alternate NOAS |
| `noas.powerium[.]net` | NOAS getAd server |
| `qa-noas.powerium[.]net` | NOAS QA server |
| `imp.powerium[.]net` | Impression logging |
| `controlium[.]net` | Controlium platform domain |
| `myipinfo[.]io` | Controlium-related; advertising frontend |
| `myweb3id[.]io` | Controlium-related |
| `bt.myweb3id[.]io` | Controlium-related |
| `events.myweb3id[.]io` | Controlium event tracking |
| `adv45.volasim[.]com` | Associated ad server (Volasim/Akedo) |
| `adv50.volasim[.]com` | Associated ad server (Volasim/Akedo) |
| `sincereaccertain[.]com` | Bindecy/Discover-Tech ad delivery (CloudFront) |

### Bindecy Infrastructure

| Domain / Indicator | Notes |
| --- | --- |
| `archer.westeurope.cloudapp.azure[.]com` | Bindecy "Archer" product server |
| `bd-mainserver.herokuapp[.]com` | Bindecy main server (Heroku) |
| `beachvibesnow[.]com` | Bindecy-attributed; cupid-ca certificate |
| `enjoymultiplecats[.]com` | Bindecy-attributed; cupid-ca certificate |
| `icecreamtester[.]com` | Bindecy-attributed; cupid-ca certificate |
| `pickarest[.]com` | Bindecy-attributed; cupid-ca certificate |
| `infoanalytics[.]live` | Bindecy-attributed; cupid-ca certificate |
| Certificate CA | `cupid-ca` (self-signed) |
| Speedtest page body hash | `sha256:` (see Citizen Lab report for full value) |

**Network forensics signature (confirmed infection sequence):**

```
Ad load → noas.mtrtb[.]com or equivalent NOAS server
       → Candiru validation server (Fingerprint C1)
       → Candiru C2 server
```

Detection of outbound connections in this sequence from any device is a strong indicator of AdFection infection.

---

## Part VIII: Recommendations

*As outlined by Citizen Lab, the Cloud Security Alliance, and Confiant.*15(https://labs.cloudsecurityalliance.org/research/csa-research-note-adfection-candiru-adtech-zero-click-202610/)

### 8.1 For Individuals and Organisations

- **Deploy DNS-level ad and tracking blockers** (e.g., Pi-hole, NextDNS, or equivalent) at the network gateway. This is the most direct control, as it prevents ad creative from ever loading on the device, blocking the NOAS callback before it can occur.
- **Disable advertising identifiers** on all managed mobile devices. On iOS: Settings > Privacy > Tracking (disable). On Android: Settings > Privacy > Ads (opt out or reset). This disrupts the targeting mechanism.
- **Use browsers with strong ad-blocking** (uBlock Origin, Brave) as a complementary layer on desktop and mobile.
- **Apply OS and app updates immediately.** Zero-click exploits require unpatched vulnerabilities to execute. Current-patch status is necessary (though not sufficient).
- **Retain network logs** for devices of high-risk personnel. Network forensics -- specifically logs showing connections to ad infrastructure followed by connections to unknown servers -- is how Al Jazeera's infections were confirmed. The IOC sequence above provides a detection pattern.
- **Prefer HTTPS.** DARK CARTOGRAPHER's MSISDN de-anonymisation relies on mobile carrier HTTP header enrichment on unencrypted HTTP traffic only. Full HTTPS (HSTS) disrupts this vector.
- **Block known Discover-Tech/Candiru domains** at DNS and network firewall level using the IOC list in Part VII.

### 8.2 For Regulators

- Investigate whether Discover-Tech, Candiru/Integrity Labs, Intelos, and Bindecy violated applicable laws (GDPR in the EU; relevant cyber laws in affected jurisdictions).1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)
- Mandate advertising platform security standards that include real-time detection of anomalous JavaScript behaviour in ad creatives.
- Regulate or prohibit the sale of RTB bid-stream data to surveillance and intelligence vendors without judicial process.
- Require disclosure when advertising identifiers are linked to phone numbers or real-world identities.
- Investigate the role of Google and IAB Europe's vendor certification frameworks in enabling six years of undetected operation.

---

## Part IX: Open Questions and Future Work

- **DARK CARTOGRAPHER attribution** -- Citizen Lab has announced a forthcoming separate report. The specific carriers and countries, the full scope of MSISDN linkage, and whether other spyware vendors access this data remain undisclosed.
- **Attribution of AdFection operators** -- Citizen Lab confirmed Candiru spyware and Discover-Tech infrastructure but was **unable to attribute the AdFection attacks to a specific government customer**. Which government(s) paid for the targeting of Al Jazeera and the Saudi Ministry of Foreign Affairs remains an open question.
- **iOS and Android infection chains** -- The confirmed infections at Al Jazeera were on Windows devices. Citizen Lab's report states AdFection works on both iOS and Android. The specific mobile exploit chains used remain undisclosed.
- **Scope of Bindecy operations** -- Discover-Tech has documented connections to Bindecy. The nature and full scale of Bindecy's use of AdFection infrastructure, and the specific exploits in Archer and Cupid, have not been detailed.
- **Scope of Intelos/AdHoc operations** -- Intelos used Controlium; the specific targets and attack chains attributable to Intelos (rather than Candiru) remain undisclosed.
- **Volasim Ltd / Akedo** -- Citizen Lab found connections between Volasim and Discover-Tech but stated it does not have conclusive evidence that Volasim knowingly participated in the delivery of mercenary spyware attacks.
- **International investigations** -- Whether EU, Israeli, or US regulators initiate formal proceedings against Discover-Tech, Candiru/Integrity Labs, Intelos, or Bindecy in light of this report remains unresolved as of publication date.

---

## Primary Sources and References

1. Marczak, B., Christl, W., Scott-Railton, J., Perry, A., Anstis, S., and Deibert, R. "Exposing AdFection: How Discover-Tech Turned Targeted Ads Into a Pipeline for Zero-Click Mercenary Spyware." Citizen Lab Report 195, University of Toronto, 15 October 2026. 1(https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)
2. Citizen Lab. "Exposing AdFection: Executive Summary." 15 October 2026. 16(https://citizenlab.ca/research/exposing-adfection-executive-summary/)
3. Confiant Threat Intelligence. "ADINT: Weaponized Ad Tech for Zero-Click Spyware and Mass Identity Vacuuming." 15 October 2026. 4(https://blog.confiant.com/p/adint-weaponized-ad-tech-for-zero-click-spyware-and-mass-identity-vacuuming)
4. Amnesty International Security Lab. "To Catch a Predator: Leak exposes the internal operations of Intellexa's mercenary spyware." December 2025. 9(https://securitylab.amnesty.org/latest/2025/12/intellexa-leaks-predator-spyware-operations-exposed/)
5. Amnesty International Security Lab. "Predator Files: Technical deep-dive into Intellexa Alliance's surveillance products." October 2023. 8(https://securitylab.amnesty.org/latest/2023/10/technical-deep-dive-into-intellexa-alliance-surveillance-products/)
6. Microsoft Security Response Center. "Protecting customers from a private-sector offensive actor using 0-day exploits and DevilsTongue malware." 15 July 2021. 6(https://www.microsoft.com/en-us/security/blog/2021/07/15/protecting-customers-from-a-private-sector-offensive-actor-using-0-day-exploits-and-devilstongue-malware/)
7. Citizen Lab. "CatalanGate: Extensive Mercenary Spyware Operation against Catalans Using Pegasus and Candiru." January 2023. 7(https://citizenlab.ca/wp-content/uploads/2025/12/Report_155-catalangate_012023_.pdf)
8. Cloud Security Alliance AI Safety Initiative. "AdFection: Mercenary Spyware Through Programmatic Ads." 19 October 2026. 15(https://labs.cloudsecurityalliance.org/research/csa-research-note-adfection-candiru-adtech-zero-click-202610/)
9. US Federal Trade Commission Office of Technology. "Unpacking Real Time Bidding through FTC's Case on Mobilewalla." December 2024. 10(https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2024/12/unpacking-real-time-bidding-through-ftcs-case-on-mobilewalla)
10. Eskimi. "Re: Citizen Lab Report." Response to Citizen Lab, 14 October 2026. 14(https://citizenlab.ca/wp-content/uploads/2026/10/Eskimi-Response-to-Request-for-Comment.pdf)
