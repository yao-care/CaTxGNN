---
layout: home
title: CaTxGNN - Canada Drug Repurposing Predictions
description: "TxGNN drug repurposing reports for 1,130 medicines in Health Canada's Drug Product Database, with evidence levels L1–L5 from clinical trials and literature."
---

# CaTxGNN

Drug repurposing predictions for Health Canada approved medications using the TxGNN deep learning model.

<!-- local-home:start（母目錄 .claude/gen_local_home_20261029.py 產生，勿手改）-->
## Canada: what this site covers

This site publishes reports for **{{ site.data.drug_stats.total_drugs }}** medicines listed in the registration data of [Health Canada](https://www.canada.ca/en/health-canada.html) (Canada).

### This site's local data

| Item | Detail |
|------|--------|
| Dataset | Drug Product Database (DPD) full data extracts: marketed (`allfiles.zip`), inactive (`allfiles_ia.zip`), dormant (`allfiles_dr.zip`) and approved (`allfiles_ap.zip`) products |
| Publisher | Health Canada |
| Download | <https://www.canada.ca/content/dam/hc-sc/documents/services/drug-product-database/allfiles.zip> (the other three files use the same address with `_ia`, `_dr` and `_ap`) |
| Product identifier | DIN |
| Updates | Automatic weekly download (every Monday); each DIN takes the DPD status (Marketed, Approved, Dormant, Cancelled…); a DIN missing from the new files keeps its previous status |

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

73 predicted drug–disease pairs on this site appear on no other of the 30 TxGNN sites.

### Highest evidence levels on this site

| Medicine | Evidence level |
|---|---|
| [Acetylcysteine](/drugs/acetylcysteine/) | L1 |
| [Bendamustine](/drugs/bendamustine/) | L1 |
| [Bromfenac](/drugs/bromfenac/) | L1 |
| [Busulfan](/drugs/busulfan/) | L1 |
| [Peginterferon Alfa-2A](/drugs/peginterferon-alfa-2a/) | L1 |
| [Ribavirin](/drugs/ribavirin/) | L1 |
| [Clofarabine](/drugs/clofarabine/) | L1 |
| [Clomipramine](/drugs/clomipramine/) | L1 |
| [Doxorubicin](/drugs/doxorubicin/) | L1 |
| [Ketorolac](/drugs/ketorolac/) | L1 |

### Medicines covered only by this site among the 30 TxGNN sites

| Medicine | Evidence level |
|---|---|
| [Etafedrine](/drugs/etafedrine/) | L3 |
| [Butamben](/drugs/butamben/) | L5 |
| [Carbon Monoxide](/drugs/carbon-monoxide/) | L5 |
| [Gramicidin D](/drugs/gramicidin-d/) | L5 |
| [Romidepsin](/drugs/romidepsin/) | L5 |
| [Butalbital](/drugs/butalbital/) | L5 |
| [Monopotassium Phosphate](/drugs/monopotassium-phosphate/) | L5 |
| [Methotrimeprazine](/drugs/methotrimeprazine/) | L5 |
| [Thyroid Porcine](/drugs/thyroid-porcine/) | L5 |
| [Anti-Inhibitor Coagulant Complex](/drugs/anti-inhibitor-coagulant-complex/) | L5 |
| [Oxtriphylline](/drugs/oxtriphylline/) | L5 |
| [Dostarlimab](/drugs/dostarlimab/) | N/A |
| [Efinaconazole](/drugs/efinaconazole/) | N/A |
| [Lodoxamide](/drugs/lodoxamide/) | N/A |
| [Piperonyl Butoxide](/drugs/piperonyl-butoxide/) | N/A |

<!-- local-home:end -->

<!-- home-lists:start（母目錄 .claude/gen_home_lists_20261214.py 產生，勿手改；清單內容由 docs/_data/local_facts.json 經 Liquid 帶入，資料檔重算後自動更新）-->
### Medicines with the most DINs in these data

| Medicine | DINs marketed | Evidence level |
|---|---|---|
{% for d in site.data.local_facts.top_licensed %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.lv }} of {{ d.lt }} | {{ d.l }} |
{% endfor %}
{% if site.data.local_facts.no_current.size > 0 %}
### Medicines with no marketed DIN

These medicines appear in these data, but none of their DINs has the status Marketed in Health Canada's Drug Product Database.

| Medicine | DINs in these data | Evidence level |
|---|---|---|
{% for d in site.data.local_facts.no_current %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.lt }} | {{ d.l }} |
{% endfor %}{% if site.data.local_facts.no_current_more > 0 %}
…and {{ site.data.local_facts.no_current_more }} more.
{% endif %}{% endif %}
{% if site.data.local_facts.recent_licence_reviews.size > 0 %}
### Latest corrections in the review logs

Facts on a report page that were checked against Health Canada's Drug Product Database (DPD) and corrected; each page lists its corrections in its Review Log.

| Medicine | Corrected on |
|---|---|
{% for d in site.data.local_facts.recent_licence_reviews limit: 8 %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.d }} |
{% endfor %}{% endif %}
<!-- home-lists:end -->

## More about this site

How the predictions are made is on [Methodology]({{ '/methodology/' | relative_url }}); the data behind them on [Data Sources]({{ '/sources/' | relative_url }}); the FHIR R4 API and open data files on [Downloads]({{ '/downloads/' | relative_url }}); the developer and contact details on [About]({{ '/about/' | relative_url }}).

## Disclaimer

This content is for **research purposes only**. Predictions are computational and have not been validated for clinical use. Always consult healthcare professionals before making any medical decisions.
