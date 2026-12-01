---
layout: default
title: Streptomycin
parent: Moderate Evidence (L3-L4)
nav_order: 319
evidence_level: L4
indication_count: 10
last_modified_at: 2026-11-12
description: "Streptomycin: predicted new indication Conjunctivitis (evidence level L4). Approved use: Pulmonary tuberculosis (other listed indications include plague…"
monitor_inn: "Streptomycin"
predicted_indications: ["conjunctivitis", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "otitis externa", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "Lyme disease", "infectious otitis interna"]
---

# Streptomycin
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **10** 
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

## Streptomycin: From Pulmonary Tuberculosis to Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Streptomycin is an aminoglycoside antibiotic originally used to treat pulmonary tuberculosis and several other bacterial infections, such as plague, tularemia and brucellosis.
The TxGNN model predicts it may be effective for **conjunctivitis**,
but the evidence is weak: there are **no clinical trials** and only **case reports, reviews and laboratory studies** among the 20 publications retrieved.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary tuberculosis (other listed indications include plague, tularemia, brucellosis, chancroid, leptospirosis) |
| Predicted New Indication | Conjunctivitis |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L4 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of streptomycin as: Bacterial 70S ribosome inhibitor ([ChEMBL CHEMBL3184791 (streptomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3184791), CC BY-SA 3.0; accessed 2026-12-01.) Based on general knowledge, streptomycin is a bactericidal aminoglycoside that inhibits the bacterial 30S ribosomal subunit.

Streptomycin is active against *Francisella tularensis* and *Brucella*, both of which can cause eye disease (oculoglandular syndrome, keratoconjunctivitis). This gives a plausible link to bacterial conjunctivitis. However, the supporting literature consists of case reports and reviews describing ocular involvement in tularemia and brucellosis. These extend the existing tularemia and brucellosis indications and are not evidence for conjunctivitis in general.

In practice, topical aminoglycosides such as tobramycin are the ophthalmic standard, and systemic streptomycin has no role in routine conjunctivitis. The TxGNN score is high, but it reflects a computational association rather than demonstrated clinical benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The retrieved publications are mostly low-level evidence. Those most relevant to the predicted indication are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38298538](https://pubmed.ncbi.nlm.nih.gov/38298538/) | 2023 | Review | Frontiers in Microbiology | Experimental and clinical data on tularemia treatment; conjunctivitis is one of the clinical presentations |
| [3317953](https://pubmed.ncbi.nlm.nih.gov/3317953/) | 1987 | Review | Survey of Ophthalmology | Review of tobramycin in ophthalmology; mentions streptomycin as the first aminoglycoside, with no streptomycin efficacy data for conjunctivitis |
| [19941479](https://pubmed.ncbi.nlm.nih.gov/19941479/) | 2010 | Review | Current Medicinal Chemistry | Neglected bacterial diseases (Buruli ulcer, trachoma); rifampin/streptomycin combination used for Buruli ulcer |
| [38941282](https://pubmed.ncbi.nlm.nih.gov/38941282/) | 2024 | Case report | Am J Case Reports | Parinaud oculoglandular syndrome caused by *F. tularensis* |
| [6789462](https://pubmed.ncbi.nlm.nih.gov/6789462/) | 1981 | Case report | South African Medical Journal | Brucella keratoconjunctivitis after accidental vaccine splash; treated with tetracyclines, co-trimoxazole, streptomycin and local chloramphenicol |
| [19584516](https://pubmed.ncbi.nlm.nih.gov/19584516/) | 2009 | Case report | Indian J Med Microbiol | Familial tularaemia cases with pharyngitis and lymphadenitis |
| [22639311](https://pubmed.ncbi.nlm.nih.gov/22639311/) | 2012 | Cohort | Mikrobiyoloji Bulteni | Clinical and laboratory features of 35 tularemia cases in Konya, Turkey |
| [21484175](https://pubmed.ncbi.nlm.nih.gov/21484175/) | 2011 | Cohort | J Ophthalmic Inflamm Infect | Bacterial causes and antibiotic resistance patterns in conjunctivitis in Lagos, Nigeria |
| [15442493](https://pubmed.ncbi.nlm.nih.gov/15442493/) | 1950 | Not classified | La Semana Médica | Primary tuberculous conjunctivitis treated with general and local streptomycin |
| [13075256](https://pubmed.ncbi.nlm.nih.gov/13075256/) | 1953 | Not classified | Rev Int Trachome | Streptomycin and chloramine instillations for seasonal conjunctivitis in rural Morocco |

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Streptomycin (as sulfate) | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text)**: kidney disease, pyoureter, hypercalcemia, nephrocalcinosis, phosphorus metabolism disease, central nervous system origin vertigo, myasthenia gravis (including adult-onset), neuromuscular junction disease, parkinsonian disorder and Parkinson disease.
- **Drug Interactions**: 100 interactions were identified. Major interactions include:
  - Botulinum toxin type A
  - Human immunoglobulin G (intravenous)
  - Bacitracin
  
  Moderate interactions include other aminoglycosides and nephrotoxic agents (amikacin, topical neomycin, amphotericin B), NSAIDs (ibuprofen, ketorolac, celecoxib, aspirin), bisphosphonates and others.
- **Class concerns noted in the literature reviewed**: Systemic aminoglycosides carry ototoxicity, vestibulotoxicity and nephrotoxicity risks.

Please refer to the package insert for further safety information, as label warnings and contraindications were not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by case reports, reviews and laboratory studies, mostly tied to tularemia and brucellosis, not to conjunctivitis in general.

<!-- review:begin ph-lic-20261031-streptomycin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction is supported only by case reports, reviews and laboratory studies, mostly tied to tularemia and brucellosis, not to conjunctivitis in general. Safer topical alternatives already exist, systemic streptomycin carries ototoxicity and nephrotoxicity risks, and the only Philippines registration is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-streptomycin-1 -->

**To proceed, the following is needed:**
- Controlled clinical evidence for streptomycin in bacterial conjunctivitis (none currently exists)
- Package insert warnings and contraindications from DOH-FDA Philippines
- Detailed mechanism of action data
- Confirmation of a suitable formulation and route (e.g., topical), since no marketed product is currently available
- Comparison against current standard topical therapies

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Safer topical alternatives already exist, systemic streptomycin carries ototoxicity and nephrotoxicity risks, and the only Philippines regis" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3184791 (streptomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3184791) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

