---
layout: default
title: Bisoprolol
parent: Model Prediction Only (L5)
nav_order: 46
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-20
description: "Bisoprolol: predicted new indication Malignant hypertensive renal disease (evidence level L5). Approved use: Hypertension (hypertensive disorder)"
monitor_inn: "Bisoprolol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
---

# Bisoprolol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Bisoprolol: From Hypertension to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Bisoprolol is a selective beta-1 blocker, originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but there are currently **0 clinical trials** and **0 publications** directly supporting this prediction. It rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (hypertensive disorder) |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for bisoprolol: "BISOPROLOL FUMARATE is a beta 1 -selective (cardioselective) adrenoceptor blocking agent without significant membrane stabilizing activity or intrinsic sympathomimetic activity in its therapeutic dosage range. Cardioselectivity is not absolute, however, and at higher doses (≥ 20 mg) bisoprolol fumarate also inhibits beta 2 -adrenoceptors, chiefly located in the bronchial and vascular musculature; to retain selectivity it is therefore important to use the lowest effective dose." ([DailyMed: bisoprolol fumarate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6517d564-ea55-4084-a8ab-34fea548c24e), label version 2026-11-11; accessed 2026-11-19.) Based on known pharmacology, bisoprolol is a selective beta-1 adrenergic blocker. Its efficacy in hypertension is established, and it may lower blood pressure partly by reducing heart rate and cardiac output and by suppressing renin release from the kidney.

Malignant hypertensive renal disease is a severe kidney complication of very high blood pressure. It is therefore closely related to the original indication, and the prediction is biologically plausible. However, it is an extension of the existing hypertension use rather than a new mechanism. In malignant hypertension, management typically relies on parenteral agents and blockade of the renin-angiotensin system, with beta-blockers in a supportive role. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions for this drug are weaker:
- **Pulmonary hypertension** (two forms, score 0.9993): no direct mechanistic rationale, and beta-blockers may be harmful because they can reduce right-ventricular reserve.
- **Braddock syndrome** (score 0.9991): no mechanistic link could be established.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature was found for the top prediction. The only literature retrieved relates to the third-ranked prediction, pulmonary hypertension owing to lung disease and/or hypoxia, and it is indirect:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19789971](https://pubmed.ncbi.nlm.nih.gov/19789971/) | 2009 | Review | Cardiovasc Drugs Ther | Effects of beta-blockers on lung function in heart failure patients |
| [23506636](https://pubmed.ncbi.nlm.nih.gov/23506636/) | 2013 | Comparative clinical study | Int J Cardiol | Carvedilol vs nebivolol vs bisoprolol in moderate heart failure (CARNEBI) |
| [23706341](https://pubmed.ncbi.nlm.nih.gov/23706341/) | 2013 | Physiological study | J Am Soc Echocardiogr | Left ventricular adaptation to acute hypoxia, with and without beta-1 blockade |
| [18845967](https://pubmed.ncbi.nlm.nih.gov/18845967/) | 2008 | Physiological study | Med Sci Sports Exerc | Beta-blockade and chemoreflex contributions to exercise capacity |
| [32363697](https://pubmed.ncbi.nlm.nih.gov/32363697/) | 2020 | In vitro/animal study | Fundam Clin Pharmacol | Bisoprolol protects myocardial cells from ischemia-reperfusion injury via PI3K/AKT/GSK3β |
| [27687650](https://pubmed.ncbi.nlm.nih.gov/27687650/) | 2016 | In vitro study | Nan Fang Yi Ke Da Xue Xue Bao | Bisoprolol pretreatment on hypoxia/reoxygenation injury in cardiomyocytes |
| [39088923](https://pubmed.ncbi.nlm.nih.gov/39088923/) | 2024 | Animal study | Int Immunopharmacol | Diosmin plus bisoprolol attenuate cobalt chloride-induced cardiotoxicity |
| [12887136](https://pubmed.ncbi.nlm.nih.gov/12887136/) | 2003 | Case report | Hypertens Res | Two cases of pheochromocytoma with tetralogy of Fallot |

None of these studies evaluates bisoprolol in patients with pulmonary hypertension or malignant hypertensive renal disease.

<!-- review:begin ph-lt-20261225-bisoprolol-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Bisoprolol as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01190436](https://clinicaltrials.gov/study/NCT01190436) | A 12-week, Multicentric Study to Evaluate the Safety and Efficacy of Bisoprolol in Filipino Hypertensive Subjects With Diabetes | Phase 4 | Completed | 125 | Research Site | 2009-12 – 2011-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-bisoprolol-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Bisoprolol | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Disease associations from the knowledge graph (not label text)**: The knowledge graph links bisoprolol with contraindications in several conditions, including asthma (intrinsic and allergic), diabetes mellitus and diabetic ketoacidosis, kidney disease, liver disease and hepatic encephalopathy, pancreatitis, gallbladder disease, systemic lupus erythematosus, psoriasis, gout, myasthenia gravis, anxiety and dysthymic disorders, and several metabolic disorders (potassium deficiency, hypercalcemia, hyperparathyroidism, phosphorus metabolism disease). These need verification against the official label. Kidney disease is directly relevant to the top predicted indication.
- **Drug Interactions**: 100 interactions were identified; the 20 listed in the compiled data are mostly Moderate, with a few Minor. Moderate examples include epinephrine, corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), anticholinergics (atropine, hyoscyamine, methscopolamine), bupropion, morphine, acetohexamide, and calcium salts. Minor examples include acetylsalicylic acid, aluminum hydroxide, and attapulgite.
- **Concern for pulmonary hypertension**: Beta-blockade may blunt compensatory cardiac output and exercise capacity in hypoxic or right-ventricle-dependent states.

Package insert warnings and contraindications were not available. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
All predictions are supported only by the computational score (L5), with no registered trials and no direct literature. The top prediction is essentially an extension of the existing hypertension indication, where beta-blockers play a supportive rather than primary role. Other predictions have weak or potentially unfavorable mechanistic links.

<!-- review:begin ph-lic-20261031-bisoprolol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Other predictions have weak or potentially unfavorable mechanistic links. The only Philippines registration is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-bisoprolol-1 -->

**To proceed, the following is needed:**
- Package insert warnings and contraindications from DOH-FDA Philippines (a blocking gap for safety screening)
- Detailed mechanism of action data (e.g., from DrugBank)
- Clinical or observational evidence for bisoprolol in malignant hypertensive renal disease or renovascular hypertension
- Safety review for kidney impairment and, for pulmonary hypertension, right-ventricular function
- Clarification of the registration status and dosage forms in the Philippines

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only Philippines registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: bisoprolol fumarate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6517d564-ea55-4084-a8ab-34fea548c24e) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

