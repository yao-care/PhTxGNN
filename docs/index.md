---
layout: default
title: Drug Repurposing Predictions — Philippines
description: "TxGNN drug repurposing reports for 353 medicines in the Philippine National Formulary, with evidence levels L1–L5 from clinical trials and literature."
last_modified_at: 2026-12-21
nav_order: 1
---

# PhTxGNN Drug Repurposing Reports

Philippine drug repurposing predictions using the TxGNN graph neural network.

{: .warning }
> **Disclaimer**: These predictions are for research purposes only. They do not constitute medical advice and require clinical validation before any clinical application.

<!-- local-home:start（母目錄 .claude/gen_local_home_20261029.py 產生，勿手改）-->
## Philippines: what this site covers

This site publishes reports for **{{ site.data.drug_stats.total_drugs }}** medicines in the [Philippine National Formulary](https://www.doh.gov.ph/philippine-national-formulary) Essential Medicines List (Philippines).

### Philippine medicine data

| Item | Detail |
|------|--------|
| Dataset | Philippine National Formulary Essential Medicines List, 8th Edition (2022) |
| Publisher | Department of Health Philippines, Pharmaceutical Division |
| Source | <https://www.doh.gov.ph/philippine-national-formulary> |
| Nature of the data | A national formulary (essential medicines list), not a registration database: FDA Philippines registration status is not included |
| Update | The list is a fixed edition and is not re-downloaded automatically. Every Monday an automated workflow checks PhilHealth advisories (philhealth.gov.ph/advisories/&lt;year&gt;/) for new formulary notices and opens an issue for review |

Details: [Data Sources]({{ '/sources/' | relative_url }}).

Reports by evidence level:

| Evidence level | Reports | Share |
|---|---|---|
| L1 | {{ site.data.drug_stats.level_counts.L1 }} | {{ site.data.drug_stats.level_counts.L1 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L2 | {{ site.data.drug_stats.level_counts.L2 }} | {{ site.data.drug_stats.level_counts.L2 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L3 | {{ site.data.drug_stats.level_counts.L3 }} | {{ site.data.drug_stats.level_counts.L3 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L4 | {{ site.data.drug_stats.level_counts.L4 }} | {{ site.data.drug_stats.level_counts.L4 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L5 | {{ site.data.drug_stats.level_counts.L5 }} | {{ site.data.drug_stats.level_counts.L5 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
{% assign na = site.data.drug_stats.total_drugs | minus: site.data.drug_stats.level_counts.L1 | minus: site.data.drug_stats.level_counts.L2 | minus: site.data.drug_stats.level_counts.L3 | minus: site.data.drug_stats.level_counts.L4 | minus: site.data.drug_stats.level_counts.L5 %}{% if na > 0 %}| N/A | {{ na }} | {{ na | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |{% endif %}

10 predicted drug–disease pairs on this site appear on no other of the 30 TxGNN sites.

### Highest evidence levels on this site

| Medicine | Evidence level |
|---|---|
| [Acetylcysteine](/drugs/acetylcysteine/) | L1 |
| [Nepafenac](/drugs/nepafenac/) | L1 |
| [Ketorolac](/drugs/ketorolac/) | L1 |
| [Dapsone](/drugs/dapsone/) | L1 |
| [Ketamine](/drugs/ketamine/) | L1 |
| [Diazepam](/drugs/diazepam/) | L2 |
| [Mycophenolate Mofetil](/drugs/mycophenolate-mofetil/) | L2 |
| [Clozapine](/drugs/clozapine/) | L2 |
| [Hydrocortisone](/drugs/hydrocortisone/) | L2 |
| [Prednisolone](/drugs/prednisolone/) | L2 |

### Medicines covered only by this site among the 30 TxGNN sites

| Medicine | Evidence level |
|---|---|
| [Interferon Alfa](/drugs/interferon-alfa/) | L5 |
| [Physostigmine](/drugs/physostigmine/) | N/A |

<!-- local-home:end -->

<!-- home-lists:start（母目錄 .claude/gen_home_lists_20261214.py 產生，勿手改；清單內容由 docs/_data/local_facts.json 經 Liquid 帶入，資料檔重算後自動更新）-->
### Medicines with the most PNF entries in these data

| Medicine | PNF entries | Evidence level |
|---|---|---|
{% for d in site.data.local_facts.top_licensed %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.lt }} | {{ d.l }} |
{% endfor %}
{% if site.data.local_facts.recent_licence_reviews.size > 0 %}
### Latest corrections in the review logs

Facts on a report page that were checked against the Philippine National Formulary (PNF) and corrected; each page lists its corrections in its Review Log.

| Medicine | Corrected on |
|---|---|
{% for d in site.data.local_facts.recent_licence_reviews limit: 8 %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.d }} |
{% endfor %}{% endif %}
<!-- home-lists:end -->

## More about this site

How the predictions are made is on [Methodology]({{ '/methodology/' | relative_url }}); the data behind them on [Data Sources]({{ '/sources/' | relative_url }}); the FHIR R4 API and open data files on [Downloads]({{ '/downloads/' | relative_url }}); the developer and contact details on [About]({{ '/about/' | relative_url }}).

---

*Last updated: {{ page.last_modified_at | date: "%Y-%m-%d" }}*
