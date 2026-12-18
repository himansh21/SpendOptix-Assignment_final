# SpendOptix Inventory Explorer

An inventory discovery and audience planning tool for Indian OTT, connected TV (CTV) and web advertising. Built for the SpendOptix.ai Product Owner take-home assignment.

**Live application:** [Open Inventory Explorer](https://himansh21.github.io/SpendOptix-Assignment_final/)

The hosted application runs directly in a modern browser. No login, installation or API key is required.

## Overview

Media planners need to compare inventory across fragmented publishers, devices, audiences and pricing models. This explorer turns a 30-row sample inventory into a searchable, filterable planning catalogue while preserving the distinction between supplied data and estimated attributes.

## Features

- Multi-dimensional filters for platform, environment, media, geography, content, language and audience segments.
- Sortable inventory results with India reach, estimated filtered reach, rate-card CPM and estimated floor CPM.
- Property-level details showing inventory offers, audience profiles and estimation assumptions.
- Campaign budget-to-impressions calculator, shortlisting and CSV export.
- Built-in test brief for a reproducible campaign-planning walkthrough.
- Responsive interface with no runtime dependencies.

## Architecture

```mermaid
flowchart LR
    A[sample.csv] --> B[Python build pipeline]
    B --> C[data.json]
    C --> D[HTML template]
    D --> E[index.html]
    E --> F[GitHub Pages / Browser]
```

Python handles data normalization, enrichment and validation at build time. HTML, CSS and vanilla JavaScript handle presentation and filtering in the browser. The generated HTML embeds the inventory, avoiding a backend, database or external API for this prototype.

## Data model and methodology

| Dimension | Approach |
| --- | --- |
| Source inventory | Preserve the original property names, inventory types, CPM and monthly users. |
| Canonical properties | Group 30 source offers into 26 properties; retain distinct inventory offers. |
| Duplicate handling | Use the maximum matching offer reach as a conservative property-level proxy rather than adding potentially overlapping audiences. |
| Audience enrichment | Editorial estimates for gender, age, household income, metro share and affinities; not independently measured. |
| Pricing | Preserve supplied CPM; estimate floor CPM using environment-specific discounts. Retain and flag high-priced inventory. |
| Supply quality | Hide uncertain India supply by default; uncertainty is not proof of non-Indian inventory. |

Filtered reach is estimated by multiplying source monthly users by the applicable metro, gender, age and income shares. Language and affinity selections determine eligibility rather than applying unsupported audience multipliers. This assumes independence between demographic dimensions and is not a measurement of unique reach.

Budget impressions are indicative: `budget / CPM × 1,000`.

Household monthly income bands (INR): Premium ≥100,000; Upper-Middle 60,000–99,999; Middle 30,000–59,999; Lower-Middle 15,000–29,999; Value <15,000.

## Example campaign

Select **Load test brief** to explore premium video inventory for women aged 25–34 in major Indian metros, with Hindi or English content and rate-card CPM below ₹250. Inspect property details to understand the premium-streaming proxy and estimated reach before shortlisting inventory.

## Run locally

Clone the repository or download it as a ZIP. Open the project directory in a terminal:

```bash
python -m http.server 8000
```

Open [http://localhost:8000](http://localhost:8000). On Windows, `py -m http.server 8000` is an alternative. You can also open `index.html` directly in a browser.

To regenerate the enriched dataset and application after editing the source or template:

```bash
python build.py
```

Python 3 is required only for rebuilding or serving through the Python HTTP server. No third-party packages are required.

## Repository structure

```text
.
├── sample.csv      # Original assignment dataset
├── build.py        # Normalization, enrichment and validation
├── data.json       # Generated inventory data
├── template.html   # Interface and client-side logic
├── index.html      # Generated, deployable application
└── README.md       # Project documentation
```

## Deployment

The generated `index.html` is hosted as a static site using GitHub Pages, with the `main` branch and repository root as the publishing source. No server process is needed in production. After changes to the dataset or template, rebuild and commit the generated files before pushing to GitHub.

## Validation and limitations

The prototype was smoke-tested in Chromium for initialization, the example campaign, property details, shortlisting and clearing filters. Exhaustive filter-combination testing has not been completed.

Audience distributions, platform availability, premium classification and floor pricing remain provisional estimates. Publisher verification is required before commercial use. The tool does not claim deduplicated cross-property reach, guaranteed impressions or independently verified audience demographics.

A production version would prioritize publisher-verified inventory metadata, measured audience distributions, overlap-aware reach estimation and automated regression tests.

## AI usage

ChatGPT assisted substantially with implementation, data-enrichment heuristics, UI refinement, documentation and testing. The derived audience attributes are estimates and require independent validation.

## Author

Himansh Sharma — SpendOptix.ai Product Owner take-home submission.
