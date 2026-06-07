# 🌿 EcoHealth Risk Observatory

**NHRC India Research Dashboard Prototype**
*"Environmental Degradation and the Emergence of New Viral Diseases: Challenges to the Right to Health and Healthy Environment"*

---

## Overview

A professional academic Streamlit dashboard visualising the relationship between environmental degradation, public health vulnerability, and human rights in India. Built as a prototype for an interdisciplinary research project submitted to the **National Human Rights Commission (NHRC), India**.

All data is **synthetic and academically calibrated** — designed to demonstrate plausible patterns consistent with published literature (CPCB, FSI, NFHS-5, ICMR) without making factual claims.

---

## Folder Structure

```
ecohealth_observatory/
│
├── app.py                    ← Main Streamlit entry point
├── requirements.txt          ← Python dependencies
├── README.md                 ← This file
│
├── data/
│   ├── __init__.py
│   └── synthetic_data.py     ← All synthetic data generators (7 datasets)
│
├── utils/
│   ├── __init__.py
│   └── chart_utils.py        ← Plotly theme helpers & colour palettes
│
└── pages/
    ├── __init__.py
    ├── p1_ehvi.py            ← Section 1: Environmental Health Vulnerability Index
    ├── p2_awareness.py       ← Section 2: Ecological Awareness Deficit (EAD)
    ├── p3_disease_map.py     ← Section 3: Disease Emergence Risk Map (ZDERI)
    ├── p4_timeline.py        ← Section 4: Deforestation/Pollution/Outbreak Timeline
    ├── p5_rights.py          ← Section 5: Human Rights Impact Panel
    ├── p6_insights.py        ← Section 6: Expert Interview Insights
    └── p7_correlation.py     ← Section 7: Correlation & Statistical Analysis
```

---

## Quick Start

### 1. Prerequisites
- Python 3.10 or higher
- pip

### 2. Set up virtual environment (recommended)
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the dashboard
```bash
cd ecohealth_observatory
streamlit run app.py
```

### 5. Open in browser
Streamlit will print a local URL (default: `http://localhost:8501`). Open it in any modern browser.

---

## Dashboard Sections

| # | Section | Key Visual | Index |
|---|---------|-----------|-------|
| 1 | Environmental Health Vulnerability Index | Horizontal bar + heatmap | EHVI |
| 2 | Awareness Deficit Analysis | Donut + grouped bar + boxplot | EAD |
| 3 | Disease Emergence Risk Map | Geo scatter + ZDERI bar | ZDERI |
| 4 | Environmental–Disease Timeline | Multi-axis line + rolling r | 2000–2023 |
| 5 | Human Rights Impact Panel | Heatmap + radar + bar | 5 rights dimensions |
| 6 | Expert Interview Insights | Quote cards + theme frequency | 4 extracts |
| 7 | Correlation & Statistical Analysis | Pearson matrix + scatter + radar | 6 indicators |

---

## Synthetic Data Methodology

### EHVI Formula
```
EHVI = (P + D + C + PD − A) / 5
```
| Symbol | Variable | Range |
|--------|----------|-------|
| P  | Air Pollution Index         | 0–100 |
| D  | Deforestation Rate Score    | 0–100 |
| C  | Climate Stress Score        | 0–100 |
| PD | Population Density Score    | 0–100 |
| A  | Public Awareness Score (↑)  | 0–100 |

**Regional calibration:** Mean values are tuned to reflect real patterns—UP/Bihar/Delhi score high; NE hill states score lower—consistent with CPCB AQI data and FSI forest cover reports.

### ZDERI Formula
```
ZDERI = 0.45·EHVI + 0.30·Wildlife_Interface + 0.25·Healthcare_Deficit
```
Weights reflect the relative contribution of environmental stress, spillover exposure, and response capacity in published zoonotic emergence models (Gibb et al., 2020; Allen et al., 2017).

### EAD Survey
420 simulated respondents across 5 demographic groups. Group-level mean awareness calibrated so healthcare workers score highest (μ≈70) and agricultural workers lowest (μ≈38), matching digital-divide patterns in environmental literacy.

### Timeline (2000–2023)
- Deforestation and pollution indices follow monotonic upward trends
- Outbreak frequency embeds a **2-year lag effect** from deforestation
- COVID-19 window (2020–2022) adds a ~22-point outbreak spike

---

## Key Statistical Results (Synthetic)

| Pair | Pearson r | Interpretation |
|------|-----------|----------------|
| Air Pollution × EHVI | ~0.88*** | Strong positive |
| Awareness × EHVI | ~−0.65*** | Protective factor |
| Deforestation × Outbreaks | ~0.87*** | Strong positive with 2yr lag |
| Pollution × Outbreaks | ~0.91*** | Strong positive |

*All p < 0.001 on N=30 (EHVI) and N=24 (timeline). Results are analytically constructed, not empirically derived.*

---

## Screenshot Suggestions for Slides

| Slide # | Recommended Capture | Section |
|---------|-------------------|---------|
| 1 | Full dashboard homepage (dark theme) | Header |
| 2 | EHVI horizontal bar chart (all states) | Section 1 |
| 3 | Sub-indicator heatmap (top 15 states) | Section 1 |
| 4 | Awareness deficit donut + grouped bar | Section 2 |
| 5 | Disease emergence geo-bubble map | Section 3 |
| 6 | Triple-axis timeline (2000–2023) | Section 4 |
| 7 | Rights deficit heatmap | Section 5 |
| 8 | Rights radar charts (Industrial Belt + Arid Region) | Section 5 |
| 9 | Dr. Arora & Dr. Hingorani quote cards | Section 6 |
| 10 | Pearson correlation matrix | Section 7 |
| 11 | Multi-state radar overlay | Section 7 |

**Pro tip:** Use browser zoom at 90% for full-width dashboard screenshots. For individual charts, use Plotly's built-in camera icon (top-right of each chart) to export high-res PNG.

---

## Customisation

- **Add real data:** Replace the `generate_*` functions in `data/synthetic_data.py` with CSV loaders
- **Change theme defaults:** Edit `DARK_CSS` / `LIGHT_CSS` in `app.py`
- **Add new states/districts:** Extend the `STATES` list in `synthetic_data.py`
- **Export charts:** Each Plotly chart has a built-in export toolbar (camera icon)

---

## Academic & Legal Framework

- **Article 21**, Constitution of India — Right to Life & Health
- **Article 47**, Constitution of India — Duty to raise nutritional standards & public health
- **ICESCR Article 12** — International right to the highest attainable standard of health
- **One Health Approach** — WHO/FAO/UNEP integrated framework
- **NHRC Guidelines** on environmental health rights

---

## References (for report bibliography)

1. Allen, T., et al. (2017). Global hotspots and correlates of emerging zoonotic diseases. *Nature Communications*, 8, 1124.
2. Gibb, R., et al. (2020). Zoonotic host diversity increases in human-dominated ecosystems. *Nature*, 584, 398–402.
3. CPCB (2023). *National Ambient Air Quality Status & Trends in India*.
4. FSI (2023). *India State of Forest Report*. Forest Survey of India.
5. NFHS-5 (2021). *National Family Health Survey 2019–21*. IIPS, Mumbai.
6. WHO (2022). *One Health Joint Plan of Action 2022–2026*.

---

## Disclaimer

This dashboard uses entirely **synthetic, artificially generated data** for research prototype demonstration. No real patient data, official government statistics, or clinical observations are used or implied. Results should not be cited as empirical findings.

---

*Built for NHRC India · Exploratory Research Prototype · Python + Streamlit + Plotly*
