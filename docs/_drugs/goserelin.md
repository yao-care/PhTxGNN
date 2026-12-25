---
layout: default
title: Goserelin
parent: Moderate Evidence (L3-L4)
nav_order: 163
evidence_level: L3
indication_count: 3
last_modified_at: 2026-11-20
description: "Goserelin: predicted new indication Amenorrhea (evidence level L3). Approved use: Endometriosis (including endometriosis of uterus)"
monitor_inn: "Goserelin"
predicted_indications: ["amenorrhea (disease)", "renal hypoplasia (disease)", "renal hypoplasia, bilateral"]
---

# Goserelin
{: .fs-9 }

Evidence Level: **L3** | Predicted Indications: **3** 
{: .fs-6 .fw-300 }

---

## Table of Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Pharmacist Assessment Report

</div>

## Goserelin: From Endometriosis to Amenorrhea
{: .text-alpha }

## One-Sentence Summary

Goserelin is a GnRH agonist originally used to treat endometriosis.
The TxGNN model predicts it may be relevant for **Amenorrhea**, with **1 clinical trial** and **16 publications** currently linked to this direction.
However, amenorrhea is largely an expected pharmacological effect of goserelin rather than a disease it treats, so the evidence mostly supports a research question, not a true new indication.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Endometriosis (including endometriosis of uterus) |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L3 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for goserelin: "ZOLADEX is a synthetic decapeptide analogue of GnRH. ZOLADEX acts as an inhibitor of pituitary gonadotropin secretion when administered in the biodegradable formulation. In animal and in vitro studies, administration of goserelin resulted in the regression or inhibition of growth of the hormonally sensitive dimethylbenzanthracene (DMBA)-induced rat mammary tumor and Dunning R3327 prostate tumor." ([DailyMed: Zoladex (goserelin) prescribing information, TerSera Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=294b168b-6e5f-4db9-bf70-d599271458b3), label version 2026-03-24; accessed 2026-11-19.) Based on known pharmacology, goserelin is a GnRH agonist. Continuous exposure desensitizes pituitary GnRH receptors, which lowers LH and FSH and reduces ovarian estradiol production. The result is a reversible, medically induced amenorrhea (ovarian suppression).

This explains why endometriosis, an estrogen-dependent condition, responds to goserelin. It also explains the very high TxGNN score: the model is probably picking up amenorrhea as a pharmacodynamic effect of the drug, not as a treatable disease.

The repurposing framing is therefore ambiguous. Deliberately inducing amenorrhea (for example, for heavy bleeding, or for ovarian protection during chemotherapy) is mechanistically plausible. Treating pathological amenorrhea would be counterproductive, because goserelin suppresses the very hormones that are already lacking.

Two further predictions, renal hypoplasia and bilateral renal hypoplasia (score 0.9906 for each), have no plausible mechanistic link, no trials and no literature. They are most likely TxGNN model (deep learning) artifacts and are not pursued here.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02132390](https://clinicaltrials.gov/study/NCT02132390) | Phase 3 | Unknown | 300 | Adjuvant toremifene with or without goserelin in premenopausal women with hormone receptor-positive stage I-IIIA breast cancer, with or without chemotherapy-induced amenorrhoea. The primary endpoint is oncologic, not amenorrhea, and no results are available. |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12488406](https://pubmed.ncbi.nlm.nih.gov/12488406/) | 2002 | RCT | J Clin Oncol | Goserelin vs CMF as adjuvant therapy in premenopausal node-positive breast cancer (ZIPP/ZEBRA study) |
| [14679153](https://pubmed.ncbi.nlm.nih.gov/14679153/) | 2003 | RCT | J Natl Cancer Inst | IBCSG Trial VIII: chemotherapy followed by goserelin vs either alone in node-negative breast cancer |
| [17159194](https://pubmed.ncbi.nlm.nih.gov/17159194/) | 2007 | RCT (secondary analysis) | J Clin Oncol | Impact of chemotherapy and/or goserelin on amenorrhea, hot flashes and quality of life |
| [28472240](https://pubmed.ncbi.nlm.nih.gov/28472240/) | 2017 | Review/Meta-analysis | Ann Oncol | OPTION trial: GnRH agonist during chemotherapy to reduce the risk of premature ovarian insufficiency |
| [1533675](https://pubmed.ncbi.nlm.nih.gov/1533675/) | 1992 | Review | J R Army Med Corps | Induction of amenorrhoea; goserelin as an effective option compared with continuous oral contraceptives |
| [12353820](https://pubmed.ncbi.nlm.nih.gov/12353820/) | 2002 | Review | Breast Cancer Res Treat | LHRH agonists in early breast cancer; reversible ovarian ablation |
| [12734855](https://pubmed.ncbi.nlm.nih.gov/12734855/) | 2003 | Review | Br J Surg | Ovarian ablation in adjuvant treatment of premenopausal breast cancer |
| [25187267](https://pubmed.ncbi.nlm.nih.gov/25187267/) | 2015 | Retrospective cohort | Cancer Res Treat | Goserelin ovarian ablation improved survival in stage II/III HR-positive breast cancer without chemotherapy-induced amenorrhea |
| [8513962](https://pubmed.ncbi.nlm.nih.gov/8513962/) | 1993 | Clinical study | Fertil Steril | Goserelin vs low-dose oral contraceptive for endometriosis-related pelvic pain |
| [16889194](https://pubmed.ncbi.nlm.nih.gov/16889194/) | 2006 | Clinical study | Akush Ginekol | Zoladex (goserelin 3.6 mg every 28 days for 6 months) in 112 patients with pelvic endometriosis |

Most of this literature concerns breast cancer and endometriosis, with amenorrhea appearing as an effect of treatment rather than as the condition being treated.

---

<!-- review:begin ph-lt-20261225-goserelin-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Goserelin as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT02941926](https://clinicaltrials.gov/study/NCT02941926) | Study to Assess the Safety and Efficacy of Ribociclib (LEE011) in Combination With Letrozole for the Treatment of Men and Pre/Postmenopausal Women Wit… | Phase 3 | Completed | 3246 | Novartis Investigative Site | 2016-11-30 – 2022-11-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-goserelin-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Goserelin (as acetate) | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Safety Considerations

- **Disease-level cautions (from the knowledge graph, not label text)**: Goserelin is linked to contraindication or caution signals in hypertension, hyperglycemia, diabetes mellitus, diabetic ketoacidosis, hypercalcemia, nephrocalcinosis, phosphorus metabolism disorders, obesity, and urinary tract obstruction.
- **Drug Interactions**: 100 interactions were identified. One is Major: **dolasetron**. Most others are Moderate and cluster in these groups:
  - Antidiabetic agents: acarbose, alogliptin, albiglutide, canagliflozin, chlorpropamide, dapagliflozin, dulaglutide, empagliflozin, glimepiride, linagliptin, metformin, saxagliptin
  - Laxatives and bowel preparations: bisacodyl, picosulfuric acid, polyethylene glycol with electrolytes
  - Other agents: famotidine, loperamide, clarithromycin, palonosetron

Please refer to the package insert for warnings and formal contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only related trial is a breast cancer study where amenorrhea is not the target, and the literature mainly describes amenorrhea as a pharmacological effect of ovarian suppression. The high TxGNN score likely reflects this association.

<!-- review:begin ph-lic-20261106-goserelin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The high TxGNN score likely reflects this association. In addition, goserelin is marketed in the Philippines (1 valid licence of 1)." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-goserelin-2 -->

**To proceed, the following is needed:**
- A clear definition of the intended use (induced amenorrhea, for example for heavy bleeding or fertility protection, versus treatment of pathological amenorrhea)
- Mechanism of action data and package insert safety information (warnings and contraindications)
- Prospective clinical evidence with amenorrhea or ovarian protection as a defined endpoint

<!-- review:begin ph-lic-20261031-goserelin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Mechanism of action data and package insert safety information (warnings and contraindications) / Clarification of regulatory status in the Philippines, since the only registration is cancelled" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-goserelin-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of regulatory status in the Philippines, since the only registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "In addition, goserelin is marketed in the Philippines (1 valid licence of 1)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zoladex (goserelin) prescribing information, TerSera Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=294b168b-6e5f-4db9-bf70-d599271458b3) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

