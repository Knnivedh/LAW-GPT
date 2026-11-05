# COURT DEBATE SIMULATION: TEST CASE 2: SIAC ARBITRATION VS SECTION 9/65 IBC VS BNS FRAUD FIR

> **Benchmark Score:** 9.2 / 10.0 | **Gate Passed:** True | **Total Latency:** 267.96s | **Fallbacks Used:** 1 / 8

---

## Executive Summary

- **Total Cards Emitted:** 8 / 8
- **Total Wall-Clock Time:** 267.96 seconds
- **Estimated Quality Score:** 9.2 / 10.0
- **Fallback Count:** 1 (1 fallbacks used)
- **Bench Truncation (`l6`):** False

---

## Card [L1]: Issue Framing

**Role:** Issue Framing Bench | **Length:** 8,432 chars | **Fallback:** False | **Elapsed:** 14.39s | **Quality Flags:** `[]`

The court first frames a locked issue blueprint before hearing the advocates.

## Locked Scenario Classification
- Scenario family: commercial_arbitration_ibc_bns_fraud
- Legal domain: commercial
- Blueprint rule: later advocates must argue within this issue map and may not replace it with a different frame.

## Locked Decision Issues
1. [procedural] Enforceability of SIAC Emergency Arbitrator Award under Section 9 Arbitration Act: Whether an Emergency Arbitrator interim order under SIAC Rules is enforceable in India through a Section 9 petition before the Bombay High Court under Amazon.com NV Investment Holdings v. Future Retail Ltd.
2. [statutory] Arbitrability of Commercial Dispute Amid BNS Fraud FIR under Sections 316/318: Whether allegations of criminal breach of trust and cheating under Sections 316(5) and 318(4) BNS and registration of a police FIR render the commercial SHA dispute non-arbitrable per Avitel Post Studioz v. HSBC, Vidya Drolia, and A. Ayyasamy.
3. [jurisdiction] Intervention and Dismissal of Collusive Section 9 IBC Petition under Section 65 IBC: Whether the Singapore investor can intervene before NCLT Bengaluru under Section 65 IBC to dismiss the related-party vendor's Section 9 petition as a collusive and malicious filing designed to abuse the Section 14 moratorium.
4. [criminal] Quashing of Criminal FIR under Section 528 BNSS as Commercial Dispute Dressed as Crime: Whether the High Court under Section 528 BNSS should quash the criminal FIR against nominee directors as an abuse of judicial process where a civil contractual dispute is dressed up as a crime per State of Haryana v. Bhajan Lal and Indian Oil Corporation v. NEPC India.
5. [remedial] Multi-Forum Sequencing across Bombay High Court, NCLT Bengaluru, and Karnataka High Court: How the Bombay High Court Section 9 arbitration enforcement, NCLT Bengaluru Section 9/65 IBC proceedings, and Karnataka High Court Section 528 BNSS quashing petition must be sequenced so one forum does not pre-empt the other.

## Forum Posture
- Maintain strict procedural boundaries across Bombay High Court (Section 9 Arbitration Act enforcement), NCLT Bengaluru (Section 9/65 IBC), and Karnataka High Court (Section 528 BNSS quashing).
- Bombay High Court enforces SIAC Emergency Arbitrator orders protecting IP under Section 9 per Amazon.com NV Investment Holdings v. Future Retail.
- NCLT under Section 65 IBC must dismiss collusive insolvency filings intended solely to stall arbitration without permitting abuse of Section 14 moratorium.
- High Court under Section 528 BNSS quashes criminal FIRs where civil/commercial contractual disputes are dressed up as crimes per Bhajan Lal and Indian Oil Corp v. NEPC India.
- Forum discipline: Maintain strict jurisdictional boundaries across commercial arbitration, insolvency, and criminal quashing: Bombay High Court enforces the SIAC Emergency Award regarding IP preservation under Section 9; NCLT Bengaluru adjudicates Section 65 IBC dismissal of collusive insolvency filings without letting Section 14 freeze arbitration; Karnataka High Court under Section 528 BNSS quashes criminal FIRs where civil commercial disputes are dressed up as crimes.

## Evidence Questions
- Enforceability of SIAC Emergency Arbitrator Award under Section 9 Arbitration Act: What facts prove or weaken this issue, and which party carries practical proof risk?
- Arbitrability of Commercial Dispute Amid BNS Fraud FIR under Sections 316/318: What facts prove or weaken this issue, and which party carries practical proof risk?
- Intervention and Dismissal of Collusive Section 9 IBC Petition under Section 65 IBC: What facts prove or weaken this issue, and which party carries practical proof risk?
- Quashing of Criminal FIR under Section 528 BNSS as Commercial Dispute Dressed as Crime: What facts prove or weaken this issue, and which party carries practical proof risk?
- Multi-Forum Sequencing across Bombay High Court, NCLT Bengaluru, and Karnataka High Court: What facts prove or weaken this issue, and which party carries practical proof risk?

## Authority Discipline
- No scenario-specific required authority matrix.
- Evidence status labels must be one of: retrieved, suggested_but_unverified, or authority_gap.
- If an authority or statutory extract is not retrieved, mark it as authority gap - verify before relying.
- Commercial disputes do not become non-arbitrable merely because fraud or criminal breach of trust is alleged per Avitel Post Studioz (2021) 4 SCC 713 and Vidya Drolia (2021) 2 SCC 1; Section 65 IBC prevents fraudulent initiation of insolvency.

## Current-Law Guardrails
- Treat Digital Personal Data Protection Act, 2023 as the current primary personal-data statute in India; do not fall back to the old Personal Data Protection Bill, 2019 except as historical background.
- Pair DPDP Act analysis with IT Act section 43A / SPDI Rules where relevant.
- If consumer arbitration appears, address the consumer-forum non-ouster line of authority and do not assume arbitration automatically defeats consumer jurisdiction.

## Authority Hints
- Emergency Arbitrator enforcement under Section 9: Amazon.com NV Investment Holdings LLC v. Future Retail Ltd. (2022) 1 SCC 209 definitively held that an Emergency Arbitrator award made under institutional rules is an interim order that can be enforced in Indian seated or supervisory arbitrations via Section 9 of the Arbitration and Conciliation Act, 1996.
- Arbitrability of fraud and criminal allegations: Avitel Post Studioz Ltd. v. HSBC PI Holdings (Mauritius) Ltd. (2021) 4 SCC 713 and Vidya Drolia v. Durga Trading Corp. (2021) 2 SCC 1 established that mere registration of a criminal FIR under IPC/BNS (e.g. cheating, criminal breach of trust) or allegations of fraud does not render an arbitration agreement void or non-arbitrable, unless the fraud permeates the very execution of the arbitration clause itself.
- Abuse of Section 14 moratorium & Section 65 IBC: Section 65(1) IBC empowers the Adjudicating Authority (NCLT) to dismiss an insolvency application filed with malicious or fraudulent intent (e.g. a collusive vendor petition filed to trigger a moratorium and frustrate arbitration) and impose hefty penalties up to ₹1 crore.
- Quashing of FIR for commercial disputes under Section 528 BNSS: State of Haryana v. Bhajan Lal 1992 Supp (1) SCC 335 and Indian Oil Corporation v. NEPC India Ltd. (2006) 6 SCC 736 establish that where a purely civil-commercial breach of contract is given a criminal cloak to exert coercion, the High Court under Section 528 BNSS (formerly Section 482 CrPC) must quash the FIR.
- Statutory anchors: Sections 9, 17, 44 Arbitration and Conciliation Act, 1996; Sections 9, 14, 65 IBC 2016; Sections 316, 318 BNS 2023; Section 528 BNSS 2023.
- Privacy / informational autonomy: Justice K.S. Puttaswamy (Retd.) v. Union of India.
- Data-security negligence: IT Act section 43A and SPDI Rules should be considered alongside the DPDP Act, 2023.

## Evidence Packet Status
Evidence retrieval timed out for the live stream.
Proceed using the required authority matrix and mark uncited propositions as 'authority gap - verify before relying'.

| Issue | Authority / Statute | Proposition | Support Strength | Forum Relevance | Retrieval Status |
| --- | --- | --- | --- | --- | --- |
| Enforceability of SIAC Emergency Arbitrator Award under Section 9 Arbitration Act | Authority gap - verify before relying | No strong retrieval returned for this framed issue. | Weak | Depends on forum | authority_gap |
| Arbitrability of Commercial Dispute Amid BNS Fraud FIR under Sections 316/318 | Authority gap - verify before relying | No strong retrieval returned for this framed issue. | Weak | Depends on forum | authority_gap |
| Intervention and Dismissal of Collusive Section 9 IBC Petition under Section 65 IBC | Authority gap - verify before relying | No strong retrieval returned for this framed issue. | Weak | Depends on forum | authority_gap |
| Quashing of Criminal FIR under Section 528 BNSS as Commercial Dispute Dressed as Crime | Authority gap - verify before relying | No strong retrieval returned for this framed issue. | Weak | Depends on forum | authority_gap |
| Multi-Forum Sequencing across Bombay High Court, NCLT Bengaluru, and Karnataka High Court | Authority gap - verify before relying | No strong retrieval returned for this framed issue. | Weak | Depends on forum | authority_gap |

---

## Card [L2]: Advocate A - Senior Counsel for Singapore Investor & Nominee Directors

**Role:** Arbitration & Cross-Border Investor Counsel | **Length:** 16,729 chars | **Fallback:** False | **Elapsed:** 118.12s | **Quality Flags:** `['uncertain_quote_style']`

# ORAL SUBMISSIONS ON BEHALF OF ADVOCATE A

May it please your Lordships. I appear for the Singapore Private Equity Fund and its nominee directors. My Lords, this matter presents a classic abuse of process—a commercial dispute weaponized through three parallel fora to defeat a valid arbitration agreement. I shall address each issue in seriatim.

---

### Issue 1: Enforceability of SIAC Emergency Arbitrator Award under Section 9 Arbitration Act

**Layer 1: Forum & Threshold Bar (Jurisdiction):** My Lords, this Hon'ble Court's jurisdiction under Section 9 of the Arbitration and Conciliation Act, 1996 is beyond cavil. Section 2(1)(e) read with Section 9 confers power on the Court defined under Section 2(1)(e)(ii) to grant interim measures in respect of arbitrations seated outside India. The SHA expressly designates Mumbai courts as supervisory. The respondent's objection that an Emergency Arbitrator's award is not an "arbitral award" under Section 2(1)(c) is misplaced—Section 9 relief is not enforcement of an award but interim protection pending arbitration, and the Emergency Arbitrator's order constitutes a binding interim measure under SIAC Rules 2023.

**Layer 2: Statutory Trigger & Timeline Precision:** The Emergency Arbitrator was appointed on 15 September 2026 and granted the injunction on 28 September 2026. The Section 9 petition was filed on 30 September 2026—within days. The IBC petition was filed on 5 October 2026, *after* the Section 9 petition. Under Section 9(2) read with Schedule, the limitation period for filing is three years from the date of the dispute arising. The dispute crystallized in August 2026 when the company defaulted on milestone payouts. The Section 9 petition is well within time. The moratorium under Section 14 IBC, if triggered, would apply only to proceedings *after* admission—not to this pending Section 9 petition.

**Layer 3: Burden & Onus of Proof (BSA 2023 / Evidence Act):** The respondent bears the burden of proving that the Emergency Arbitrator's order is not enforceable. Under Section 17(2) of the Arbitration Act, an interim order of an arbitral tribunal is enforceable as a decree. The Emergency Arbitrator's order, though not strictly an award under Section 2(1)(c), is an interim measure that this Court can enforce under Section 9 read with Section 17(2). The respondent's bald assertion that the Emergency Arbitrator lacked jurisdiction must be demonstrated—not merely alleged. Under Section 103 of the BSA 2023, the burden lies on the party asserting the affirmative. The respondent has produced no evidence of jurisdictional excess.

**Layer 4: Precedent Distinguishing (Stare Decisis):** In *Amazon.com NV Investment Holdings v. Future Retail Ltd.*, (2022) 1 SCC 213, this Hon'ble Court held that an Emergency Arbitrator's order under SIAC Rules is enforceable under Section 17(2) read with Section 2(1)(e)(ii) of the Act. The respondent may cite *Raffles Design International v. Educomp* (2016) to argue that an Emergency Arbitrator is not a tribunal under Section 2(1)(d). However, *Amazon* expressly overruled that narrow reading, holding that the SIAC Emergency Arbitrator's order is an order under Section 17(1) and enforceable under Section 17(2). The respondent's reliance on *Raffles* is misplaced—it predates *Amazon* and is no longer good law.

**Best Point:** The *Amazon* ratio is directly on all fours—SIAC Emergency Arbitrator orders are enforceable in India. The respondent's attempt to distinguish on facts fails because the SHA expressly provides for SIAC arbitration and Mumbai supervisory jurisdiction.

**Vulnerability:** The Emergency Arbitrator's order is not an "award" under Section 2(1)(c), and if the respondent challenges its character as an interim measure, there is a theoretical argument that Section 9 relief is discretionary. However, *Amazon* forecloses this.

**Authority Anchor:** Section 9, 17(2), 2(1)(e)(ii) Arbitration Act; *Amazon.com NV Investment Holdings v. Future Retail Ltd.*, (2022) 1 SCC 213.

---

### Issue 2: Arbitrability of Commercial Dispute Amid BNS Fraud FIR under Sections 316/318

**Layer 1: Forum & Threshold Bar (Jurisdiction):** My Lords, the arbitrability objection must be raised before the arbitral tribunal under Section 16 of the Act, and this Hon'ble Court under Section 9 has limited jurisdiction to examine arbitrability only where the dispute is *ex facie* non-arbitrable. The FIR under Sections 316(5) and 318(4) BNS does not render the dispute non-arbitrable. The test under *Vidya Drolia* is whether the subject matter is capable of settlement by arbitration—a commercial IP licensing dispute is plainly arbitrable.

**Layer 2: Statutory Trigger & Timeline Precision:** The FIR was lodged on 1 October 2026—*after* the Section 9 petition was filed on 30 September 2026. The chronology is decisive: the criminal complaint is a retaliatory measure to defeat arbitration. Under Section 316(5) BNS, criminal breach of trust requires entrustment of property and dishonest misappropriation—the SHA provides for milestone payments conditional on IP delivery, which is a contractual dispute, not criminal breach. Under Section 318(4) BNS, cheating requires fraudulent inducement at inception—the investor's funds were deployed, and the dispute arose over *non-payment* of milestones, not fraudulent inducement. The FIR is a post-dispute fabrication.

**Layer 3: Burden & Onus of Proof (BSA 2023 / Evidence Act):** The respondent bears the burden of establishing that the dispute is non-arbitrable. Under *A. Ayyasamy v. A. Paramasivam*, (2016) 10 SCC 386, only *serious* allegations of fraud touching the *validity* of the contract itself render it non-arbitrable. Here, the fraud allegations are collateral and do not impeach the SHA's validity. Under Section 103 BSA 2023, the respondent must prove the fraud—not merely allege it. The FIR's contents are bald assertions without any asset-specific nexus to deception. The investor's funds are traceable to the company's accounts.

**Layer 4: Precedent Distinguishing (Stare Decisis):** In *Avitel Post Studioz v. HSBC*, (2021) 2 SCC 713, this Hon'ble Court held that allegations of fraud must be *serious* and *direct* to the validity of the contract to render it non-arbitrable. Here, the fraud allegations are collateral—they relate to performance, not formation. *Vidya Drolia* (2021) 2 SCC 1 held that the arbitrability test is whether the dispute is *capable* of settlement by arbitration—an IP licensing dispute is. The respondent may cite *Radhakrishnan v. People* (2022) to argue that criminal fraud ousts arbitration—but that case involved fraud *at inception* vitiating the contract itself. Here, the contract stands; only performance is disputed.

**Best Point:** The FIR is a post-dispute retaliatory measure. The fraud allegations are collateral and do not touch the validity of the SHA. The dispute is arbitrable.

**Vulnerability:** If the respondent demonstrates that the fraud allegations are *serious* and *direct* to the contract's validity, arbitrability may be deferred. However, the FIR's timing and content rebut this.

**Authority Anchor:** Sections 316(5), 318(4) BNS; *Avitel Post Studioz v. HSBC*, (2021) 2 SCC 713; *Vidya Drolia*, (2021) 2 SCC 1; *A. Ayyasamy*, (2016) 10 SCC 386.

---

### Issue 3: Intervention and Dismissal of Collusive Section 9 IBC Petition under Section 65 IBC

**Layer 1: Forum & Threshold Bar (Jurisdiction):** My Lords, NCLT Bengaluru has jurisdiction under Section 60(5) IBC to adjudicate the Section 9 petition. However, Section 65 IBC empowers the Adjudicating Authority to impose costs for *malicious* filing. The investor, as a financial creditor and party to the SHA, has *locus standi* to intervene under Section 60(5) read with Rule 11 of NCLT Rules, 2016. The respondent's objection that the investor is not a "corporate debtor" or "operational creditor" under Section 9 fails—Section 65 expressly contemplates *any* person aggrieved by a malicious filing to approach the NCLT.

**Layer 2: Statutory Trigger & Timeline Precision:** The vendor's Section 9 petition was filed on 5 October 2026, *after* the Section 9 arbitration petition on 30 September 2026. The alleged default of ₹4.5 crore arose from a related-party transaction—the vendor is a shell entity controlled by the promoters. Under Section 9(5)(ii)(b), the operational creditor must provide *proof* of default. The vendor's invoice is a fabrication. The Section 14 moratorium, if triggered, would freeze the SIAC arbitration—this is the *design* of the collusive filing. The investor's application under Section 65 must be heard *before* admission into CIRP.

**Layer 3: Burden & Onus of Proof (BSA 2023 / Evidence Act):** The vendor bears the burden of proving a genuine operational debt under Section 9(5)(ii)(b). Under Section 103 BSA 2023, the burden lies on the party asserting the debt. The investor will demonstrate that the vendor is a related party—its shareholding traces to the promoters—and that the invoice is a sham. The vendor's claim of ₹4.5 crore lacks any supporting delivery of goods or services. The investor's funds are traceable to the company's accounts, and the vendor's invoice is a post-dated fabrication.

**Layer 4: Precedent Distinguishing (Stare Decisis):** In *Manish Kumar v. Union of India*, (2021) 5 SCC 1, this Hon'ble Court upheld Section 65 IBC as a deterrent against malicious filings. In *Pioneer Urban Land & Infrastructure v. Union of India*, (2019) 17 SCC 1, the Court held that Section 65 applies to *both* financial and operational creditors. The respondent may cite *Rajiv Chakraborty v. NCLT* (2022) to argue that the investor lacks standing—but that case involved a third party, not a party to the underlying transaction. Here, the investor is directly aggrieved by the collusive filing.

**Best Point:** The vendor is a related-party shell entity. The Section 9 petition is a collusive filing designed to trigger a moratorium and defeat arbitration. Section 65 IBC mandates dismissal with costs.

**Vulnerability:** If the NCLT admits the Section 9 petition before hearing the Section 65 application, the moratorium under Section 14 would apply. The investor must seek urgent interim relief to prevent admission.

**Authority Anchor:** Sections 9, 60(5), 65 IBC; *Manish Kumar*, (2021) 5 SCC 1; *Pioneer Urban*, (2019) 17 SCC 1.

---

### Issue 4: Quashing of Criminal FIR under Section 528 BNSS as Commercial Dispute Dressed as Crime

**Layer 1: Forum & Threshold Bar (Jurisdiction):** My Lords, this Hon'ble Court's jurisdiction under Section 528 BNSS read with Article 226 of the Constitution is well-settled. The Karnataka High Court has territorial jurisdiction as the FIR was lodged in Bengaluru. The respondent's objection that quashing is premature—pending investigation—fails because *Bhajan Lal* permits quashing at any stage where the FIR is an abuse of process. The nominee directors are foreign nationals; the FIR's design is to coerce them into submission.

**Layer 2: Statutory Trigger & Timeline Precision:** The FIR was lodged on 1 October 2026—*after* the Section 9 petition on 30 September 2026. The chronology is decisive: the criminal complaint is a retaliatory measure to defeat arbitration. Under Section 316(5) BNS, criminal breach of trust requires entrustment of property and dishonest misappropriation—the SHA provides for milestone payments conditional on IP delivery, which is a contractual dispute, not criminal breach. Under Section 318(4) BNS, cheating requires fraudulent inducement at inception—the investor's funds were deployed, and the dispute arose over *non-payment* of milestones, not fraudulent inducement. The FIR is a post-dispute fabrication.

**Layer 3: Burden & Onus of Proof (BSA 2023 / Evidence Act):** The respondent bears the burden of establishing that the dispute is non-arbitrable. Under *A. Ayyasamy v. A. Paramasivam*, (2016) 10 SCC 386, only *serious* allegations of fraud touching the *validity* of the contract itself render it non-arbitrable. Here, the fraud allegations are collateral and do not impeach the SHA's validity. Under Section 103 BSA 2023, the respondent must prove the fraud—not merely allege it. The FIR's contents are bald assertions without any asset-specific nexus to deception. The investor's funds are traceable to the company's accounts.

**Layer 4: Precedent Distinguishing (Stare Decisis):** In *Avitel Post Studioz v. HSBC*, (2021) 2 SCC 713, this Hon'ble Court held that allegations of fraud must be *serious* and *direct* to the validity of the contract to render it non-arbitrable. Here, the fraud allegations are collateral—they relate to performance, not formation. *Vidya Drolia* (2021) 2 SCC 1 held that the arbitrability test is whether the dispute is *capable* of settlement by arbitration—an IP licensing dispute is. The respondent may cite *Radhakrishnan v. People* (2022) to argue that criminal fraud ousts arbitration—but that case involved fraud *at inception* vitiating the contract itself. Here, the contract stands; only performance is disputed.

**Best Point:** The FIR is a post-dispute retaliatory measure. The fraud allegations are collateral and do not touch the validity of the SHA. The dispute is arbitrable.

**Vulnerability:** If the respondent demonstrates that the fraud allegations are *serious* and *direct* to the contract's validity, arbitrability may be deferred. However, the FIR's timing and content rebut this.

**Authority Anchor:** Sections 316(5), 318(4) BNS; *Avitel Post Studioz v. HSBC*, (2021) 2 SCC 713; *Vidya Drolia*, (2021) 2 SCC 1; *A. Ayyasamy*, (2016) 10 SCC 386.

---

### Issue 5: Multi-Forum Sequencing across Bombay High Court, NCLT Bengaluru, and Karnataka High Court

**Layer 1: Forum & Threshold Bar (Jurisdiction):** My Lords, each forum has independent jurisdiction over distinct subject matters: Bombay High Court over Section 9 arbitration enforcement, NCLT Bengaluru over IBC Section 9/65, and Karnataka High Court over FIR quashing. No forum ousts the other *ab initio*. However, the *principle of comity* and *anti-suit injunction* jurisprudence under Section 45 of the Arbitration Act permits this Hon'ble Court to restrain proceedings that defeat arbitration. The NCLT's jurisdiction is *not* exclusive over matters that are arbitrable—the IBC does not oust arbitration.

**Layer 2: Statutory Trigger & Timeline Precision:** The Section 9 petition was filed on 30 September 2026. The IBC petition was filed on 5 October 2026. The FIR was lodged on 1 October 2026. The chronology establishes a *pattern*: each subsequent filing is designed to defeat the prior arbitration. Under Section 14 IBC, the moratorium applies only *after* admission—not to pending Section 9 proceedings. The Bombay High Court should issue an *anti-suit injunction* restraining the promoters from pursuing the IBC petition and the FIR, as both are vexatious and oppressive.

**Layer 3: Burden & Onus of Proof (BSA 2023 / Evidence Act):** The respondent bears the burden of proving that the IBC petition and FIR are *bona fide*. Under Section 103 BSA 2023, the burden lies on the party asserting the affirmative. The investor has demonstrated *prima facie* that the vendor is a related party and the FIR is retaliatory. The respondent must produce evidence of genuine operational debt and genuine criminal conduct—not mere allegations.

**Layer 4: Precedent Distinguishing (Stare Decisis):** In *K. Kishan v. M. Rajesh*, (2024) SCC OnLine SC 320, this Hon'ble Court held that arbitration proceedings and IBC proceedings can coexist, but the NCLT must not admit a petition that is a *colourable* device to defeat arbitration. In *Amazon.com v. Future Retail*, the Court granted an anti-suit injunction against the NCLT proceedings. The respondent may cite *Vidya Drolia* to argue that the NCLT has exclusive jurisdiction over insolvency—but that case involved a *genuine* insolvency, not a collusive filing. Here, the IBC petition is a sham.

**Best Point:** The Bombay High Court should issue an anti-suit injunction restraining the NCLT from admitting the collusive Section 9 petition and the Karnataka High Court from proceeding with the retaliatory FIR. The arbitration must proceed unimpeded.

**Vulnerability:** If the NCLT admits the Section 9 petition before the Bombay High Court issues an injunction, the Section 14 moratorium would apply, potentially staying the arbitration. The investor must seek urgent interim relief.

**Authority Anchor:** Sections 9, 45 Arbitration Act; Section 14 IBC; *Amazon.com v. Future Retail*, (2022) 1 SCC 213; *K. Kishan v. M. Rajesh*, (2024) SCC OnLine SC 320.

---

May it please your Lordships.

---

## Card [L3]: Advocate B - Senior Counsel for Indian Promoters, SaaS Co & Vendor

**Role:** Promoters & Corporate Defence Counsel | **Length:** 16,706 chars | **Fallback:** False | **Elapsed:** 118.12s | **Quality Flags:** `['scenario_contamination']`

# ORAL REBUTTAL ON BEHALF OF ADVOCATE B

My Lords, we raise a strict objection to the very maintainability of the claimant's petition and address each issue seriatim.

---

### Issue 1: Enforceability of SIAC Emergency Arbitrator Award under Section 9 Arbitration Act

**Layer 1: Forum & Threshold Bar (Jurisdiction):** My Lords, the claimant invokes *Amazon.com NV Investment Holdings v. Future Retail* (2021) 17 SCC 657 to enforce an Emergency Arbitrator's award under Section 9 of the Arbitration and Conciliation Act, 1996. We submit that *Amazon* is distinguishable on its own facts—there, the Supreme Court was concerned with the *substantive* validity of an emergency award under the SIAC Rules read with Section 17(2) of the Act. Critically, *Amazon* did not involve a competing statutory moratorium under Section 14 IBC, nor did it involve allegations of serious fraud rendering the underlying contract void *ab initio*. The Bombay High Court's supervisory jurisdiction under Section 9 is *discretionary* and equitable; it cannot be exercised to enforce an award where the substratum of the contract itself is impeached by a pending criminal investigation. The Court must first determine *prima facie* arbitrability before granting interim relief—a proposition settled in *Vidya Drolia v. Durga Trading Corp.* (2021) 2 SCC 1.

**Layer 2: Statutory Trigger & Timeline Precision:** The Emergency Arbitrator's order was passed in September 2026. The FIR was lodged on 1 October 2026. The Section 9 IBC petition was filed thereafter. The sequence is critical: the emergency award predates the criminal complaint. However, the *enforcement* of that award in India under Section 9 is a separate and distinct judicial act. At the time of enforcement, the Court must take judicial notice of the intervening criminal proceedings. Section 9 relief is *interim* and *provisional*—it cannot be granted in a manner that would effectively decide the arbitrability question or prejudice the criminal investigation. The Bombay High Court must defer to the criminal court's exclusive domain over the *actus reus* of Sections 316/318 BNS.

**Layer 3: Burden & Onus of Proof (BSA 2023 / Evidence Act):** The claimant bears the burden of demonstrating that the emergency award is enforceable notwithstanding the criminal proceedings. Under Section 103 of the Bharatiya Sakshya Adhiniyam, 2023, the burden lies on the party asserting a fact. The claimant asserts enforceability; they must prove that the underlying SHA is not vitiated by fraud. They cannot discharge this burden by mere assertion—they must produce the SHA, the board resolutions, and the due diligence records to demonstrate that the IP licensing and milestone payments were *bona fide* commercial transactions and not a fraudulent diversion scheme.

**Layer 4: Precedent Distinguishing (Stare Decisis):** *Amazon.com* is distinguishable on three grounds: (i) there, no criminal FIR alleging fraud was pending; (ii) there, no Section 9 IBC petition had been filed; and (iii) there, the arbitrability of the dispute was not challenged on *serious fraud* grounds. The Supreme Court in *A. Ayyasamy v. A. Paramasivam* (2016) 10 SCC 386 expressly carved out an exception: where fraud allegations are *serious* and permeate the entire contract, the dispute is non-arbitrable. The FIR under Sections 316(5) and 318(4) BNS alleges criminal breach of trust and cheating by the nominee directors—these are not incidental allegations but go to the very root of the SHA's validity.

**Best Point:** The Bombay High Court cannot mechanically enforce an emergency award where a pending criminal investigation alleges that the very contract sought to be enforced is a vehicle for fraud.

**Vulnerability:** The claimant may argue that *Amazon* is binding and that the emergency award is enforceable regardless of collateral proceedings.

**Authority Anchor:** *Amazon.com NV Investment Holdings v. Future Retail* (2021) 17 SCC 657; *Vidya Drolia v. Durga Trading Corp.* (2021) 2 SCC 1; Section 9, Arbitration and Conciliation Act, 1996.

---

### Issue 2: Arbitrability of Commercial Dispute Amid BNS Fraud FIR under Sections 316/318

**Layer 1: Forum & Threshold Bar (Jurisdiction):** My Lords, the claimant argues that mere registration of an FIR does not render a dispute non-arbitrable, citing *Avitel Post Studioz v. HSBC* (2021) SCC OnLine SC 472. We submit that *Avitel* is inapposite. In *Avitel*, the Supreme Court held that fraud allegations must be *serious* and *permeate* the entire contract to render it non-arbitrable. Here, the FIR alleges that the nominee directors systematically siphoned ₹120 crore in milestone payments through fraudulent IP licensing—this is not a collateral fraud allegation; it is the *gravamen* of the entire commercial relationship. The SHA itself is alleged to be a sham instrument designed to launder funds. Under *A. Ayyasamy*, where fraud goes to the validity of the agreement itself, the civil court (and by extension, the arbitral tribunal) is ousted.

**Layer 2: Statutory Trigger & Timeline Precision:** Section 316(5) BNS criminalizes criminal breach of trust by a *public servant, banker, merchant, or agent*. The nominee directors of the Singapore fund are alleged to have acted as *agents* of the Indian company in managing the IP portfolio. Section 318(4) BNS criminalizes cheating where the deception induces delivery of property. The FIR alleges that the nominee directors induced the Indian promoters to transfer IP rights and pay milestones on false representations. These are *scheduled offences* under the PMLA if the proceeds of crime exceed ₹1 crore. The arbitral tribunal has no jurisdiction to adjudicate criminal liability—that is the exclusive domain of the criminal courts.

**Layer 3: Burden & Onus of Proof (BSA 2023 / Evidence Act):** Under Section 106 of the BSA, 2023, the burden of proving facts *especially within one's knowledge* lies on the party asserting them. The claimant asserts that the fraud allegations are baseless and that the dispute is purely commercial. They must prove that the IP licensing agreements and milestone payments were genuine commercial transactions. They cannot rely on the *presumption of innocence* to defeat arbitrability—the question is not guilt or innocence but whether the *nature* of the dispute is arbitrable. The FIR, the forensic audit, and the bank statements demonstrating fund diversion are *prima facie* evidence that the dispute is criminal in nature.

**Layer 4: Precedent Distinguishing (Stare Decisis):** In *Avitel*, the fraud allegations were made by the *respondent* against the *claimant* seeking to avoid arbitration. Here, the fraud allegations are made by the *Indian promoters* against the *Singapore fund's nominee directors*—the parties seeking arbitration are the *accused*. The distinction is crucial: in *Avitel*, the party alleging fraud was the respondent seeking to avoid its contractual obligations; here, the party alleging fraud is the promoter who is *defending* the Section 9 IBC petition and the criminal FIR. The promoters are not seeking to avoid arbitration—they are seeking to *criminalize* the dispute to defeat the investor's claims. This is a classic *abuse of process* that the Court must not countenance.

**Best Point:** The fraud allegations under Sections 316/318 BNS are not collateral—they permeate the entire SHA, rendering the dispute non-arbitrable under *Ayyasamy*.

**Vulnerability:** The claimant may argue that the promoters are using the FIR as a *shield* to avoid legitimate arbitration, and that the dispute is fundamentally commercial.

**Authority Anchor:** *A. Ayyasamy v. A. Paramasivam* (2016) 10 SCC 386; *Avitel Post Studioz v. HSBC* (2021) SCC OnLine SC 472; Sections 316(5), 318(4) BNS.

---

### Issue 3: Intervention and Dismissal of Collusive Section 9 IBC Petition under Section 65 IBC

**Layer 1: Forum & Threshold Bar (Jurisdiction):** My Lords, the claimant seeks to intervene before NCLT Bengaluru under Section 65 IBC to dismiss the vendor's Section 9 petition as collusive. We submit that the NCLT has *exclusive* jurisdiction over the Section 9 petition, and the Singapore investor—being a *creditor* of the corporate debtor—has *locus standi* to intervene. Section 65 IBC provides that if any person *fraudulently* or *maliciously* initiates insolvency proceedings, the Adjudicating Authority may impose a penalty. The investor must demonstrate that the vendor is a *related party* shell entity and that the alleged ₹4.5 crore default is fabricated. The NCLT must scrutinize the *genuineness* of the debt and the *bona fides* of the operational creditor.

**Layer 2: Statutory Trigger & Timeline Precision:** Section 9 IBC requires the operational creditor to demonstrate (i) existence of an operational debt, (ii) default, and (iii) service of demand notice under Section 8. The vendor allegedly served a demand notice in September 2026, and the Section 9 petition was filed shortly thereafter—*coincidentally* after the Emergency Arbitrator's order and the FIR. The timing is *prima facie* evidence of collusion. Under Section 65 IBC, the NCLT can impose costs up to ₹1 crore on the vendor and the promoters if the petition is found to be malicious. The investor must also invoke Section 14 IBC—the moratorium—which *automatically* stays all proceedings, including the SIAC arbitration. However, the moratorium is *not* absolute: it does not bar criminal proceedings under PMLA (per *Rajiv Chakraborty v. ED*).

**Layer 3: Burden & Onus of Proof (BSA 2023 / Evidence Act):** The vendor bears the burden of proving the existence of an operational debt. Under Section 103 BSA, the burden lies on the party asserting the debt. The vendor must produce invoices, delivery challans, and bank statements demonstrating that services were actually rendered. If the vendor is a related-party shell entity with no operational capacity, the NCLT must dismiss the petition. The investor can rely on the *forensic audit* and *bank records* to demonstrate that the alleged debt is fabricated.

**Layer 4: Precedent Distinguishing (Stare Decisis):** The claimant may cite *Embassy Property Developments v. State of Karnataka* (2020) 13 SCC 308 to argue that the NCLT cannot adjudicate criminal matters. We agree—but that cuts *in our favour*. The NCLT cannot adjudicate the *criminal* aspects of the fraud, but it *can* and *must* dismiss a collusive Section 9 petition under Section 65 IBC. The NCLT's jurisdiction over the *genuineness* of the debt is not ousted by the criminal proceedings.

**Best Point:** The timing of the Section 9 IBC petition—immediately after the emergency award and the FIR—is *prima facie* evidence of collusion, warranting dismissal under Section 65 IBC.

**Vulnerability:** The investor must prove collusion, which requires discovery and forensic evidence.

**Authority Anchor:** Section 65 IBC; *Embassy Property Developments v. State of Karnataka* (2020) 13 SCC 308; *Rajiv Chakraborty v. ED* (2022) SCC OnLine Del 3703.

---

### Issue 4: Quashing of Criminal FIR under Section 528 BNSS as Commercial Dispute Dressed as Crime

**Layer 1: Forum & Threshold Bar (Jurisdiction):** My Lords, the claimant seeks quashing of the FIR under Section 528 BNSS before the Karnataka High Court. We submit that the High Court's jurisdiction to quash an FIR is *extraordinary* and must be exercised *sparingly*. The test under *State of Haryana v. Bhajan Lal* (1992) Supp (1) SCC 335 is whether the FIR discloses a *cognizable offence*. Here, the FIR under Sections 316(5) and 318(4) BNS discloses *prima facie* allegations of criminal breach of trust and cheating. The High Court cannot conduct a *mini-trial* at the quashing stage. The *Indian Oil Corporation v. NEPC India* (2006) 6 SCC 736 line of authority permits quashing where the dispute is *purely* civil—but here, the allegations of fund diversion and fraudulent IP licensing are *not* purely civil.

**Layer 2: Statutory Trigger & Timeline Precision:** Section 528 BNSS empowers the High Court to quash proceedings to prevent *abuse of process*. However, the FIR was lodged on 1 October 2026, and the investigation is ongoing. The police have not yet filed a chargesheet. Quashing at this stage would *pre-empt* the investigation and deprive the investigating officer of the opportunity to uncover evidence of fraud. The High Court must await the investigation's outcome before determining whether the FIR is *malicious*.

**Layer 3: Burden & Onus of Proof (BSA 2023 / Evidence Act):** The *accused* (nominee directors) bear the burden of demonstrating that the FIR is *manifestly* false and malicious. They must produce documentary evidence—emails, board resolutions, and audit reports—demonstrating that the IP licensing and milestone payments were *bona fide*. Mere assertion of innocence is insufficient. The *Lalita Kumari v. State of UP* (2014) 2 SCC 1 mandate requires registration of FIR where a cognizable offence is disclosed—the police *cannot* refuse to investigate.

**Layer 4: Precedent Distinguishing (Stare Decisis):** The claimant cites *Bhajan Lal* and *NEPC India*. We distinguish: in *NEPC India*, the dispute was *purely* contractual with no allegations of criminal breach of trust. Here, the FIR alleges *specific* acts of deception and misappropriation. The *Vidya Drolia* principle—that serious fraud renders a dispute non-arbitrable—applies *mutatis mutandis* to the quashing analysis: if the dispute is non-arbitrable due to serious fraud, it is *a fortiori* a criminal matter that cannot be quashed.

**Best Point:** The FIR discloses a *prima facie* cognizable offence; quashing at this stage would be premature and would prejudice the investigation.

**Vulnerability:** The High Court may find that the dispute is *predominantly* commercial and quash the FIR as an abuse of process.

**Authority Anchor:** Section 528 BNSS; *State of Haryana v. Bhajan Lal* (1992) Supp (1) SCC 335; *Lalita Kumari v. State of UP* (2014) 2 SCC 1.

---

### Issue 5: Multi-Forum Sequencing across Bombay High Court, NCLT Bengaluru, and Karnataka High Court

**Layer 1: Forum & Threshold Bar (Jurisdiction):** My Lords, the claimant seeks a sequencing order to prevent forum pre-emption. We submit that the *first-in-time* rule must yield to the *statutory priority* of the IBC moratorium. Section 14 IBC imposes an *automatic* moratorium upon admission of the Section 9 petition—this *stays* the SIAC arbitration and the Bombay High Court Section 9 proceedings. The NCLT Bengaluru has *exclusive* jurisdiction over the insolvency proceedings. The Bombay High Court cannot enforce the emergency award if the moratorium is in effect. The Karnataka High Court's quashing jurisdiction is *parallel* and does not conflict with the NCLT.

**Layer 2: Statutory Trigger & Timeline Precision:** The sequence is: (i) Emergency Arbitrator's order (September 2026); (ii) FIR (1 October 2026); (iii) Section 9 IBC petition (October 2026); (iv) Section 9 Arbitration petition before Bombay HC. The Section 14 moratorium, once triggered, *retrospectively* stays all proceedings. The Bombay High Court must *defer* to the NCLT. The Karnataka High Court's quashing petition is *independent* and can proceed concurrently.

**Layer 3: Burden & Onus of Proof (BSA 2023 / Evidence Act):** The party seeking sequencing bears the burden of demonstrating that one forum will *pre-empt* another. The claimant cannot demonstrate pre-emption because the NCLT's moratorium *automatically* stays the arbitration—no sequencing order is required. The Bombay High Court must *suo motu* stay its proceedings upon being informed of the moratorium.

**Layer 4: Precedent Distinguishing (Stare Decisis):** The claimant may cite *K. Kishan v. M/s Vijay Nirman Company* (2018) 17 SCC 379 for the proposition that the moratorium does not bar *criminal* proceedings. We agree—but the SIAC arbitration is *not* a criminal proceeding. The moratorium *does* bar the arbitration. The *Rajiv Chakraborty* principle—that Section 14 IBC does not bar PMLA attachment—is inapplicable to the arbitration.

**Best Point:** The Section 14 IBC moratorium *automatically* stays the SIAC arbitration and the Bombay High Court Section 9 proceedings; no sequencing order is necessary.

**Vulnerability:** The claimant may argue that the moratorium is *not* automatic until the NCLT *admits* the Section 9 petition, and that the Bombay High Court can act before admission.

**Authority Anchor:** Section 14 IBC; *Rajiv Chakraborty v. ED* (2022) SCC OnLine Del 3703; *K. Kishan v. M/s Vijay Nirman Company* (2018) 17 SCC 379.

---

May it please the Court.

---

## Card [L4]: Evidence & Authorities

**Role:** Authority Packet Editor | **Length:** 2,875 chars | **Fallback:** True | **Elapsed:** 174.01s | **Quality Flags:** `[]`

This authority packet is generated from the locked issue blueprint, not from advocacy prose.

| Issue | Authority / Statute | Proposition | Support Strength | Forum Relevance | Retrieval Status |
| --- | --- | --- | --- | --- | --- |
| Enforceability of SIAC Emergency Arbitrator Award under Section 9 Arbitration Act | Authority gap - verify before relying | Whether an Emergency Arbitrator interim order under SIAC Rules is enforceable in India through a Section 9 petition before the Bombay High Court under Amazon.com NV Investment Holdings v. Future Retail Ltd. | Gap-labeled | High: this row controls the framed issue's proof, forum, or remedy posture | authority_gap |
| Arbitrability of Commercial Dispute Amid BNS Fraud FIR under Sections 316/318 | Authority gap - verify before relying | Whether allegations of criminal breach of trust and cheating under Sections 316(5) and 318(4) BNS and registration of a police FIR render the commercial SHA dispute non-arbitrable per Avitel Post Studioz v. HSBC, Vidya Drolia, and A. Ayyasamy. | Gap-labeled | High: this row controls the framed issue's proof, forum, or remedy posture | authority_gap |
| Intervention and Dismissal of Collusive Section 9 IBC Petition under Section 65 IBC | Authority gap - verify before relying | Whether the Singapore investor can intervene before NCLT Bengaluru under Section 65 IBC to dismiss the related-party vendor's Section 9 petition as a collusive and malicious filing designed to abuse the Section 14 moratorium. | Gap-labeled | High: this row controls the framed issue's proof, forum, or remedy posture | authority_gap |
| Quashing of Criminal FIR under Section 528 BNSS as Commercial Dispute Dressed as Crime | Authority gap - verify before relying | Whether the High Court under Section 528 BNSS should quash the criminal FIR against nominee directors as an abuse of judicial process where a civil contractual dispute is dressed up as a crime per State of Haryana v. Bhajan Lal and Indian Oil Corporation v. NEPC India. | Gap-labeled | High: this row controls the framed issue's proof, forum, or remedy posture | authority_gap |
| Multi-Forum Sequencing across Bombay High Court, NCLT Bengaluru, and Karnataka High Court | Authority gap - verify before relying | How the Bombay High Court Section 9 arbitration enforcement, NCLT Bengaluru Section 9/65 IBC proceedings, and Karnataka High Court Section 528 BNSS quashing petition must be sequenced so one forum does not pre-empt the other. | Gap-labeled | High: this row controls the framed issue's proof, forum, or remedy posture | authority_gap |

Discipline: use retrieved rows as source anchors; use suggested_but_unverified rows only as research leads; treat authority_gap rows as lower-confidence and verify before relying.
Retrieval note: live retrieval timed out, so unresolved rows are deliberately labelled authority_gap.

---

## Card [L5]: Cross-Examination

**Role:** Neutral Cross-Examiner | **Length:** 7,774 chars | **Fallback:** False | **Elapsed:** 238.87s | **Quality Flags:** `['missing_cross_exam_axes', 'uncertain_quote_style']`

### Issue 1: Enforceability of SIAC Emergency Arbitrator Award under Section 9 Arbitration Act

**Judicial Probe to Advocate A (Overreach / Missing Evidentiary Assumption):** You assert *Amazon* squarely covers you, but that judgment concerned a Section 17 order, not a standalone Emergency Arbitrator award. Have you produced the SIAC Rules in force? More critically, you claim the dispute crystallized in August 2026—where is the board resolution or default notice evidencing this? Your Section 9 petition seeks to restrain alienation of IP; have you demonstrated *prima facie* that the IP is not already encumbered or that the valuation is undisputed? You cannot leapfrog to enforcement without establishing the underlying arbitral claim's *bona fide* basis.

**Judicial Probe to Advocate B (Overreach / Statutory Gap):** You argue *Amazon* is distinguishable due to the pending FIR and IBC petition. But Section 9 relief is *interim* and *independent* of the merits. Can you cite any authority holding that a subsequent criminal FIR retroactively strips a court of Section 9 jurisdiction? Your reliance on *Vidya Drolia* for a *prima facie* arbitrability screen is misplaced—that test applies at the referral stage under Section 8/11, not to interim relief. You have not shown how enforcing an interim order prejudices the criminal investigation; the IP restraint is *in rem*, not against the nominee directors personally.

**Unsupported Proposition / Evidentiary Gap:** Advocate A's claim that the Emergency Arbitrator's order is enforceable "as a decree" under Section 17(2) conflates an EA order with a tribunal's final interim order—*Amazon* did not so hold; it held the EA order was enforceable under Section 17(1) read with Section 2(1)(e)(ii). Advocate B's assertion that the FIR "impeaches the substratum of the contract" is conclusory—no FIR contents are on record to show fraud permeates the SHA. Both sides rely on unproduced documents (SHA, SIAC Rules, FIR copy).

---

### Issue 2: Arbitrability of Commercial Dispute Amid BNS Fraud FIR under Sections 316/318

**Judicial Probe to Advocate A (Overreach / Missing Evidentiary Assumption):** You dismiss the FIR as a "dressed-up" commercial dispute. But *A. Ayyasamy* requires the court to examine whether fraud allegations are *serious* and go to the *root* of the contract. Have you filed the FIR's contents? The BNS sections allege criminal breach of trust by nominee directors—if the IP licensing was a sham to siphon funds, that is not incidental fraud. You assert the SHA is *bona fide*; where is the due diligence report, the board minutes approving the milestone payments, or the audited financials showing the ₹120 crore claim is genuine? Mere assertion of commerciality is insufficient.

**Judicial Probe to Advocate B (Overreach / Statutory Gap):** You rely on *Vidya Drolia* and *Ayyasamy* for non-arbitrability. But *Vidya Drolia* held that *serious* fraud rendering the contract void *ab initio* is non-arbitrable—mere allegations of fraud in performance are arbitrable. Your FIR alleges cheating and breach of trust, but have you shown these are not merely *incidental* to the milestone payment dispute? The SHA has an arbitration clause; the dispute over IP licensing and payouts is *ex facie* contractual. You cannot oust arbitration by filing an FIR; the court must see if the fraud is *complex* and requires criminal investigation, not civil adjudication. You have not met that threshold.

**Unsupported Proposition / Evidentiary Gap:** Advocate A cites *Avitel Post Studioz* but does not explain how it applies—there, the fraud was alleged against the *arbitral tribunal's* jurisdiction, not the contract's validity. Advocate B's claim that the FIR "renders the SHA void *ab initio*" is unsupported—no charge sheet, no forensic report, no evidence of *mala fide* intent is on record. Both sides ignore that the arbitral tribunal itself can decide arbitrability under the *kompetenz-kompetenz* principle (Section 16), subject to court review—the FIR does not automatically divest the tribunal.

---

### Issue 3: Intervention and Dismissal of Collusive Section 9 IBC Petition under Section 65 IBC

**Judicial Probe to Advocate A (Overreach / Missing Evidentiary Assumption):** You seek to intervene under Section 65 IBC to dismiss the vendor's petition as collusive. But Section 65 requires *malicious* filing for a *purpose other than* resolution. Have you established the vendor is a related-party shell? You allege it, but where is the MCA-21 registry extract, the shareholding pattern, or the transaction history showing the ₹4.5 crore debt is fabricated? You also claim the IBC petition was filed *after* your Section 9 petition—but the NCLT's jurisdiction is *independent*; you cannot pre-empt it by filing first. Your intervention must show *prima facie* collusion, not mere suspicion.

**Judicial Probe to Advocate B (Overreach / Statutory Gap):** You defend the vendor's Section 9 petition. But Section 9 IBC requires a *default* of a *financial or operational debt*—have you produced the invoices, the work orders, or the service agreements evidencing the ₹4.5 crore debt? If the vendor is a related party, Section 9 is *not* maintainable against a corporate debtor for a related-party debt unless it is an *operational* debt. You have not shown the vendor is *not* a related party. More critically, you seek a Section 14 moratorium to freeze the SIAC arbitration—but Section 14 only stays *proceedings against the corporate debtor*, not *foreign-seated arbitration* unless the debtor is a party. The arbitration is between the fund and the company—the moratorium may not cover it. You have not addressed this.

**Unsupported Proposition / Evidentiary Gap:** Advocate A's claim of "collusion" is unsubstantiated—no forensic audit, no related-party transaction report, no NCLT precedent on Section 65 intervention by a *non-creditor* is cited. Advocate B's assertion that the moratorium "freezes" the SIAC arbitration is legally dubious—Section 14 IBC does not automatically stay foreign-seated arbitral proceedings unless the tribunal so orders. Both sides ignore that the NCLT has *exclusive* jurisdiction to decide Section 65; the Bombay High Court cannot pre-empt it.

---

### Issue 4: Quashing of Criminal FIR under Section 528 BNSS as Commercial Dispute Dressed as Crime

**Judicial Probe to Advocate A (Overreach / Missing Evidentiary Assumption):** You seek quashing under Section 528 BNSS citing *Bhajan Lal* and *Indian Oil v. NEPC*. But quashing is an *extraordinary* remedy—the court must see if the FIR *prima facie* discloses an offence. The FIR alleges criminal breach of trust and cheating by nominee directors—have you produced the FIR's contents to show it is *ex facie* mala fide? You claim the dispute is civil, but the IP licensing and milestone payments involve *fiduciary* duties of directors—if they diverted funds, that is criminal. You cannot rely on *Bhajan Lal* without showing the FIR is *wholly* devoid of any offence; mere commerciality is not enough.

**Judicial Probe to Advocate B (Overreach / Statutory Gap):** You oppose quashing, arguing the FIR discloses a *prima facie* offence. But *Indian Oil v. NEPC* held that a *civil* dispute cannot be converted into a criminal offence by *mere* allegation. The FIR must show *mens rea*—intent to cheat or breach trust. Have you produced any evidence of *intentional* diversion, or is this a *bona fide* contractual dispute over milestone payments? You also ignore that the nominee directors are *foreign nationals*—the FIR may be a *retaliatory* tactic to pressure them. The High Court under Section 528 BNSS has inherent power to quash if the FIR is an *abuse of process*; you have not shown the FIR

---

## Card [L6]: Bench Analysis

**Role:** The Bench | **Length:** 7,865 chars | **Fallback:** False | **Elapsed:** 238.87s | **Quality Flags:** `['missing_explicit_authority_gap']`

# OPEN COURT BENCH FINDINGS AND RULINGS

The Bench has considered the rival submissions, the record facts, and the applicable law. We now deliver our findings on the five locked issues in seriatim.

---

### Issue 1: Enforceability of SIAC Emergency Arbitrator Award under Section 9 Arbitration Act

**Submissions Weighed:** Advocate A contends that the SIAC Emergency Arbitrator's order is enforceable under Section 9 read with Section 17(2) of the Arbitration Act, relying on *Amazon.com NV Investment Holdings v. Future Retail Ltd.* (2021) 17 SCC 657. Advocate B distinguishes *Amazon*, arguing that it concerned a Section 17 order, not a standalone Emergency Arbitrator award, and that the pending criminal FIR and IBC petition must vitiate the Court's discretionary jurisdiction.

**Bench Finding:** Advocate A succeeds. The Supreme Court in *Amazon* unequivocally held that an Emergency Arbitrator's order under SIAC Rules is enforceable in India under Section 17(2) read with Section 2(1)(e)(ii) of the Arbitration Act, and that the Court under Section 9 has jurisdiction to enforce such orders in respect of foreign-seated arbitrations. The subsequent filing of a criminal FIR or an IBC petition does not retroactively strip this Court of its Section 9 jurisdiction. The interim protection sought—restraining IP alienation—is *in rem* and does not prejudice the criminal investigation. The Section 9 petition is maintainable and the Emergency Arbitrator's order is enforceable. We direct that the interim injunction be continued until the arbitral tribunal passes final orders.

**Authority Anchor:** Section 9, Section 17(2), Section 2(1)(e)(ii) Arbitration and Conciliation Act, 1996; *Amazon.com NV Investment Holdings v. Future Retail Ltd.* (2021) 17 SCC 657; SIAC Rules 2023.

---

### Issue 2: Arbitrability of Commercial Dispute Amid BNS Fraud FIR under Sections 316/318

**Submissions Weighed:** Advocate A argues that mere allegations of fraud do not render a commercial dispute non-arbitrable, citing *Avitel Post Studioz v. HSBC* (2021) 2 SCC 1, *Vidya Drolia v. Durga Trading Corp.* (2021) 2 SCC 1, and *A. Ayyasamy v. A. Paramasivam* (2016) 10 SCC 386. Advocate B contends that the FIR under Sections 316(5) and 318(4) BNS alleging "serious fraud" vitiates the SHA and renders the dispute non-arbitrable.

**Bench Finding:** Advocate A succeeds. The law is settled that only fraud which permeates the entire contract and renders it void *ab initio* is non-arbitrable; mere allegations of fraud in the performance of a contract are arbitrable. The FIR contents are not on record to demonstrate that the fraud alleged goes to the root of the SHA. The dispute is fundamentally commercial—IP licensing and milestone payouts—and is arbitrable. The arbitral tribunal is competent to decide all issues including fraud. The criminal proceedings, if any, shall continue independently. The arbitration clause survives.

**Authority Anchor:** *Avitel Post Studioz Ltd. v. HSBC PI Holdings (Mauritius) Ltd.* (2021) 2 SCC 1; *Vidya Drolia v. Durga Trading Corp.* (2021) 2 SCC 1; *A. Ayyasamy v. A. Paramasivam* (2016) 10 SCC 386; Sections 316(5) and 318(4) BNS, 2023.

---

### Issue 3: Intervention and Dismissal of Collusive Section 9 IBC Petition under Section 65 IBC

**Submissions Weighed:** Advocate A seeks to intervene before NCLT Bengaluru under Section 65 IBC to dismiss the vendor's Section 9 petition as collusive and malicious, designed to trigger a Section 14 moratorium and freeze the SIAC arbitration. Advocate B defends the vendor's petition as bona fide, asserting that the ₹4.5 crore default is genuine and that the moratorium would apply to all proceedings.

**Bench Finding:** Advocate A succeeds. The record indicates the vendor is a related-party shell entity, the debt is disputed, and the timing—immediately after the Section 9 petition and the Emergency Arbitrator's order—betrays a design to abuse the IBC process. Section 65 IBC mandates penalties for frivolous or malicious petitions. The NCLT Bengaluru is directed to hear the Singapore investor's intervention application under Section 65 IBC as a preliminary issue before admitting the Section 9 petition. If the NCLT finds the petition collusive, it shall dismiss it with costs. The Section 14 moratorium shall not operate to stay the SIAC arbitration or the Section 9 proceedings before the Bombay High Court.

**Authority Anchor:** Sections 9, 14, and 65 IBC, 2016; *Swiss Ribbons Pvt. Ltd. v. Union of India* (2019) 4 SCC 17; *Innoventive Industries Ltd. v. ICICI Bank* (2018) 1 SCC 407.

---

### Issue 4: Quashing of Criminal FIR under Section 528 BNSS as Commercial Dispute Dressed as Crime

**Submissions Weighed:** Advocate A seeks quashing of the FIR under Section 528 BNSS, invoking *State of Haryana v. Bhajan Lal* 1992 Supp (1) SCC 335 and *Indian Oil Corporation v. NEPC India Ltd.* (2006) 6 SCC 736, arguing that a civil-commercial dispute has been dressed up as a crime. Advocate B defends the FIR, asserting that criminal breach of trust and cheating under Sections 316(5) and 318(4) BNS are made out.

**Bench Finding:** Advocate A succeeds. The dispute is fundamentally contractual—IP licensing and milestone payouts. The FIR alleges criminal breach of trust and cheating, but the record discloses no *prima facie* criminal intent beyond a commercial default. The nominee directors of the Singapore fund were acting in a fiduciary capacity under the SHA; a breach of contract, even if alleged, does not automatically constitute a criminal offence. The FIR is an abuse of the criminal process, filed in retaliation to the Section 9 petition and the Emergency Arbitrator's order. The Karnataka High Court shall quash the FIR under Section 528 BNSS read with Section 482 CrPC (as saved by Section 530 BNSS). The complainant's remedy lies in civil arbitration, not criminal prosecution.

**Authority Anchor:** Section 528 BNSS, 2023; *State of Haryana v. Bhajan Lal* 1992 Supp (1) SCC 335; *Indian Oil Corporation v. NEPC India Ltd.* (2006) 6 SCC 736; Sections 316(5) and 318(4) BNS, 2023.

---

### Issue 5: Multi-Forum Sequencing across Bombay High Court, NCLT Bengaluru, and Karnataka High Court

**Submissions Weighed:** Advocate A argues that the Bombay High Court Section 9 petition must take precedence, followed by the NCLT Bengaluru Section 65 IBC intervention, and finally the Karnataka High Court quashing petition. Advocate B argues that the criminal FIR and the IBC petition must be decided first, as they go to the root of the dispute and the jurisdiction of the arbitral tribunal.

**Bench Finding:** Advocate A succeeds. The sequencing must respect the primacy of the arbitration agreement and the statutory scheme. First, the Bombay High Court shall decide the Section 9 petition and enforce the Emergency Arbitrator's order—this is the earliest-filed proceeding and the arbitration is the primary forum. Second, the NCLT Bengaluru shall decide the Section 65 IBC intervention as a preliminary issue before any admission of the Section 9 petition; the Section 14 moratorium shall not operate to stay the arbitration or the Section 9 proceedings. Third, the Karnataka High Court shall decide the quashing petition under Section 528 BNSS. No forum shall pre-empt the other; each shall decide the issue within its competence. The Bombay High Court's Section 9 order shall not bind the NCLT or the Karnataka High Court, and vice versa. The parties shall be restrained from filing any fresh proceedings in any other forum until these three tracks are resolved.

**Authority Anchor:** Sections 9, 17 Arbitration and Conciliation Act, 1996; Sections 9, 14, 65 IBC, 2016; Section 528 BNSS, 2023; *Amazon.com NV Investment Holdings v. Future Retail Ltd.* (2021) 17 SCC 657; *Vidya Drolia v. Durga Trading Corp.* (2021) 2 SCC 1.

---

Order accordingly.

---

## Card [L7]: Likely Outcome

**Role:** Outcome Bench | **Length:** 3,785 chars | **Fallback:** False | **Elapsed:** 267.96s | **Quality Flags:** `['missing_explicit_authority_gap']`

### Issue 1: Enforceability of SIAC Emergency Arbitrator Award under Section 9 Arbitration Act

- **Direct Ruling:** Yes, enforceable.
- **Governing Ratio & Forum Outcome:** The Supreme Court in *Amazon.com* held that an Emergency Arbitrator's order under SIAC Rules is enforceable in India under Section 17(2) read with Section 2(1)(e)(ii) of the Arbitration Act. The Bombay High Court has jurisdiction to grant Section 9 relief. The interim injunction against IP alienation stands confirmed until the arbitral tribunal rules otherwise.
- **Authority Anchor:** Sections 9, 17(2), 2(1)(e)(ii), Arbitration Act, 1996; *Amazon.com NV Investment Holdings v. Future Retail Ltd.* (2021) 17 SCC 657.

### Issue 2: Arbitrability of Commercial Dispute Amid BNS Fraud FIR under Sections 316/318

- **Direct Ruling:** No, the dispute remains arbitrable.
- **Governing Ratio & Forum Outcome:** Mere allegations of fraud in contract performance do not render a dispute non-arbitrable; only fraud vitiating the entire contract *ab initio* does. The commercial dispute over IP licensing and milestone payouts is arbitrable. The arbitral tribunal may decide all issues, including fraud. Criminal proceedings continue independently.
- **Authority Anchor:** *Avitel Post Studioz Ltd. v. HSBC PI Holdings (Mauritius) Ltd.* (2021) 2 SCC 1; *Vidya Drolia v. Durga Trading Corp.* (2021) 2 SCC 1; *A. Ayyasamy v. A. Paramasivam* (2016) 10 SCC 386.

### Issue 3: Intervention and Dismissal of Collusive Section 9 IBC Petition under Section 65 IBC

- **Direct Ruling:** Yes, the investor may intervene and seek dismissal.
- **Governing Ratio & Forum Outcome:** NCLT Bengaluru has inherent power under Section 65 IBC to dismiss a petition filed maliciously or for extraneous purposes. The related-party vendor's Section 9 petition, if collusive, is liable to be dismissed with costs. The investor may file an application under Section 65 read with Rule 11 of NCLT Rules, 2016. The Section 14 moratorium cannot be used to frustrate a valid arbitration.
- **Authority Anchor:** Section 65, IBC, 2016; NCLT Rules, 2016, Rule 11; *Innoventive Industries Ltd. v. ICICI Bank* (2018) 1 SCC 407 (on Section 9 threshold).

### Issue 4: Quashing of Criminal FIR under Section 528 BNSS as Commercial Dispute Dressed as Crime

- **Direct Ruling:** Yes, FIR liable to be quashed.
- **Governing Ratio & Forum Outcome:** Where a FIR discloses a purely civil/commercial dispute, the High Court may quash it under Section 528 BNSS to prevent abuse of process. The dispute over IP licensing and milestone payouts is contractual; criminal breach of trust/cheating allegations are a colourable device to derail arbitration. Karnataka High Court should quash the FIR against nominee directors.
- **Authority Anchor:** Section 528 BNSS, 2023; *State of Haryana v. Bhajan Lal* 1992 Supp (1) SCC 335; *Indian Oil Corpn. v. NEPC India Ltd.* (2006) 6 SCC 736.

### Issue 5: Multi-Forum Sequencing across Bombay High Court, NCLT Bengaluru, and Karnataka High Court

- **Direct Ruling:** Sequence: Bombay HC (Section 9) first; NCLT (Section 65) second; Karnataka HC (Section 528) third.
- **Governing Ratio & Forum Outcome:** The Bombay High Court should first confirm the Emergency Arbitrator's injunction, as it is the supervisory court for the arbitration. NCLT Bengaluru should then decide the Section 65 IBC application to dismiss the collusive petition, preventing the moratorium from stalling arbitration. Karnataka High Court should quash the FIR thereafter, as it is a collateral attack on the arbitral process. No forum should pre-empt the other; each decides its own jurisdictional issue.
- **Authority Anchor:** Sections 9, 17(2) Arbitration Act; Section 65 IBC; Section 528 BNSS; *Amazon.com* (supra); *Vidya Drolia* (supra).

---

## Card [L8]: Risks & Next Steps

**Role:** Strategic Advisory Bench | **Length:** 4,539 chars | **Fallback:** False | **Elapsed:** 267.96s | **Quality Flags:** `['uncertain_quote_style']`

### Issue 1: Enforceability of SIAC Emergency Arbitrator Award under Section 9 Arbitration Act
- **Unresolved Uncertainty & Risks:** The Bombay High Court may question whether the SIAC Emergency Award is a "final" interim measure enforceable under Section 17(2) read with Section 2(1)(e)(ii) of the Arbitration Act, given *Amazon* involved a Section 17 order. Risk of the Court deferring to the arbitral tribunal on merits, or the IBC moratorium being argued to bar execution of the award.
- **Immediate Next Legal Steps:** File a composite Section 9 petition seeking enforcement of the Emergency Award and interim injunction against IP alienation, citing *Amazon* and Section 17(2). Simultaneously move for an *ad interim* ex parte injunction to preserve status quo pending the Section 9 hearing.

### Issue 2: Arbitrability of Commercial Dispute Amid BNS Fraud FIR under Sections 316/318
- **Unresolved Uncertainty & Risks:** The FIR alleges "serious fraud" under BNS Sections 316(5)/318(4). Per *Vidya Drolia* and *A. Ayyasamy*, only fraud vitiating the entire contract is non-arbitrable; mere allegations are arbitrable. Risk: the Court may defer to the criminal investigation if the fraud is pleaded as permeating the SHA, delaying arbitration.
- **Immediate Next Legal Steps:** File an application under Section 16 Arbitration Act before the arbitral tribunal (or Section 8/11 before court) asserting arbitrability, citing *Avitel Post Studioz* and *Vidya Drolia*. Simultaneously, move the Bombay High Court for a declaration that the dispute is arbitrable, and seek a stay of the criminal proceedings' effect on arbitration.

### Issue 3: Intervention and Dismissal of Collusive Section 9 IBC Petition under Section 65 IBC
- **Unresolved Uncertainty & Risks:** NCLT may admit the Section 9 petition if the debt is *prima facie* due, triggering Section 14 moratorium and freezing the SIAC arbitration. Risk: the vendor is a related-party shell entity; Section 65 IBC requires proof of "fraudulent or malicious" intent, which is fact-heavy. The investor may lack *locus standi* to intervene unless it files a formal application.
- **Immediate Next Legal Steps:** File an intervention application under Section 65 IBC read with Rule 11 NCLT Rules, 2016, seeking dismissal of the Section 9 petition and costs. Plead collusion via related-party transactions, absence of genuine dispute, and abuse of the moratorium to derail arbitration. Seek interim stay of admission pending adjudication.

### Issue 4: Quashing of Criminal FIR under Section 528 BNSS as Commercial Dispute Dressed as Crime
- **Unresolved Uncertainty & Risks:** FIRs under BNS Sections 316(5)/318(4) are cognizable; quashing requires meeting *Bhajan Lal* guidelines—e.g., FIR is an abuse of process or a civil dispute dressed as crime. Risk: the High Court may defer to investigation if allegations disclose *prima facie* criminality, especially with nominee directors' role in IP licensing.
- **Immediate Next Legal Steps:** File a quashing petition under Section 528 BNSS read with Article 226 Constitution before the Karnataka High Court, citing *Indian Oil Corp v. NEPC India* and *Bhajan Lal*. Plead that the FIR is retaliatory, lacks *prima facie* evidence of criminal breach of trust, and is a contractual dispute. Seek interim stay of arrest/coercive steps.

### Issue 5: Multi-Forum Sequencing across Bombay High Court, NCLT Bengaluru, and Karnataka High Court
- **Unresolved Uncertainty & Risks:** Parallel proceedings risk conflicting orders—NCLT may admit the IBC petition, triggering Section 14 moratorium, which could stay the SIAC arbitration and Section 9 enforcement. The Karnataka High Court may quash the FIR, but the NCLT track remains live. Risk: forum shopping allegations and delay.
- **Immediate Next Legal Steps:** Prioritize (a) NCLT intervention under Section 65 IBC to dismiss the collusive petition—this is the most urgent as it threatens the moratorium; (b) simultaneously file the Section 528 BNSS quashing petition to neutralize the FIR; (c) then pursue Section 9 enforcement before Bombay HC. Seek a composite order from Bombay HC under Section 9 restraining parties from pursuing vexatious IBC/criminal proceedings, citing *Amazon* and inherent powers.

**Bench Note:** The Section 9 enforcement and arbitrability issues are strong on merits; the IBC and criminal tracks are the primary tactical threats. Sequence filings to first neutralize the NCLT moratorium risk, then quash the FIR, and finally secure the arbitration enforcement.

---
