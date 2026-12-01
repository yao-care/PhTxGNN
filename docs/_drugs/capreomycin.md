---
layout: default
title: Capreomycin
parent: Model Prediction Only (L5)
nav_order: 58
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-12
description: "Capreomycin: predicted new indication Gout (evidence level L5). Approved use: Pulmonary tuberculosis"
monitor_inn: "Capreomycin"
predicted_indications: ["gout", "rheumatoid arthritis", "osteoarthritis", "sclerosing cholangitis", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "meningococcal infection", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type"]
---

# Capreomycin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Capreomycin: From Pulmonary Tuberculosis to Gout
{: .text-alpha }

## One-Sentence Summary

Capreomycin is an injectable antibiotic originally used to treat pulmonary tuberculosis.
The TxGNN model predicts it may be effective for **gout**, but there are currently **0 clinical trials** and **0 publications** supporting this direction.
The prediction is based on the model's output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary tuberculosis |
| Predicted New Indication | Gout |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of capreomycin as: 70S ribosome inhibitor ([ChEMBL CHEMBL2218913 (capreomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2218913), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, capreomycin is a cyclic peptide, aminoglycoside-like antibiotic that inhibits bacterial protein synthesis. Its efficacy in tuberculosis is established, but no mechanistic link to gout has been identified.

Gout is driven by urate crystal-induced inflammation. Capreomycin has no known activity on urate metabolism or the NLRP3 inflammasome pathway. The high score (0.9991) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Its known kidney and hearing toxicity is also a concern in gout patients, who frequently have renal comorbidity.

Other predictions from the model show the same pattern. They include rheumatoid arthritis, osteoarthritis, sclerosing cholangitis, meningococcal infection and several rare congenital skeletal disorders. None has any supporting trial or publication. Meningococcal infection is the most biologically coherent, because capreomycin is an antibacterial. However, its activity is directed at mycobacteria, and effective, well-established alternatives exist.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Capreomycin | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Disease-related cautions from the knowledge graph** (not label text): kidney disease, liver disease, gallbladder disease, potassium deficiency, hearing loss disorders, pyoureter, and X-linked mixed deafness with perilymphatic gusher.
- **Drug Interactions**: 58 interactions were identified in total. The main ones are:
  - **Major**: kanamycin and neomycin (additive toxicity is a concern with other aminoglycoside-type agents).
  - **Moderate**: amphotericin B (including lipid complex, cholesteryl sulfate and liposomal forms), corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, beclomethasone), proton pump inhibitors (omeprazole, esomeprazole, lansoprazole, dexlansoprazole, rabeprazole), mesalazine, balsalazide, olsalazine and exenatide.

Please refer to the package insert for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The gout prediction rests only on a model score, with no clinical trials, no literature and no plausible mechanism. Capreomycin also has significant toxicity.

<!-- review:begin ph-lic-20261106-capreomycin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Capreomycin also has significant toxicity, and its only Philippines registration has been cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-capreomycin-1 -->

**To proceed, the following is needed:**
- Mechanism of action data, and any evidence of activity on urate or inflammatory pathways
- Preclinical or in vitro evidence supporting a gout effect
- Package insert warnings and contraindications, to complete the safety review
- A renal and hearing safety assessment for the target population
- Clarification of the market and supply situation

<!-- review:begin ph-lic-20261106-capreomycin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the market and supply situation, given the cancelled registration" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-capreomycin-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "and its only Philippines registration has been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "given the cancelled registration" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2218913 (capreomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2218913) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

