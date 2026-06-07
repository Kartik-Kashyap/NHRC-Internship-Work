"""
data/synthetic_data.py
======================
Generates all synthetic but academically plausible demo data for the
EcoHealth Risk Observatory. Data is modelled on real Indian state-level
patterns (e.g. NFHS-5, CPCB, FSI reports) but is entirely fictional
and intended only for illustrative/research-prototype purposes.
"""

import numpy as np
import pandas as pd

# ── Reproducible randomness ──────────────────────────────────────────────────
RNG = np.random.default_rng(42)

# ── Indian states used throughout ───────────────────────────────────────────
STATES = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar",
    "Chhattisgarh", "Goa", "Gujarat", "Haryana", "Himachal Pradesh",
    "Jharkhand", "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra",
    "Manipur", "Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab",
    "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
    "Uttar Pradesh", "Uttarakhand", "West Bengal",
    "Delhi", "Jammu & Kashmir",
]

# ── 1. Environmental Health Vulnerability Index (EHVI) ──────────────────────
def generate_ehvi_data() -> pd.DataFrame:
    """
    EHVI = (P + D + C + PD - A) / N
    P  = Air Pollution Index     (0-100)
    D  = Deforestation Rate      (0-100)
    C  = Climate Stress Score    (0-100)
    PD = Population Density Score(0-100)
    A  = Public Awareness Score  (0-100)
    N  = Normalisation constant (5)

    Scores are calibrated so that densely populated / heavily industrialised
    states (UP, Bihar, Delhi) score high, while north-eastern / hill states
    score lower — consistent with published environmental indices.
    """
    n = len(STATES)

    # Base scores with realistic regional differentiation
    pollution     = RNG.normal([75,30,45,80,50,25,65,70,35,70,
                                55,40,60,65,30,28,25,27,52,68,
                                58,22,55,60,35,85,38,62,92,42], 6, n).clip(10,100)
    deforestation = RNG.normal([48,62,58,52,68,30,40,35,45,72,
                                42,35,65,45,58,65,55,62,60,32,
                                38,50,38,42,55,50,48,45,15,40], 7, n).clip(5,100)
    climate_stress= RNG.normal([65,40,52,72,55,35,68,70,38,60,
                                52,48,70,58,42,38,30,35,60,65,
                                78,28,60,62,45,80,42,55,75,50], 8, n).clip(10,100)
    pop_density   = RNG.normal([60,15,52,85,45,30,55,72,28,55,
                                58,62,50,68,38,32,20,25,50,72,
                                58,18,65,60,42,90,35,75,98,45], 5, n).clip(5,100)
    awareness     = RNG.normal([52,38,45,35,40,68,55,50,62,38,
                                60,75,42,58,52,55,58,52,45,55,
                                42,65,65,58,48,32,60,52,68,50], 8, n).clip(10,100)

    ehvi = ((pollution + deforestation + climate_stress + pop_density - awareness) / 5).clip(0, 100)

    df = pd.DataFrame({
        "State": STATES,
        "Air_Pollution_Index": pollution.round(1),
        "Deforestation_Rate": deforestation.round(1),
        "Climate_Stress": climate_stress.round(1),
        "Population_Density_Score": pop_density.round(1),
        "Awareness_Score": awareness.round(1),
        "EHVI": ehvi.round(2),
    })
    # Risk tier
    df["Risk_Tier"] = pd.cut(
        df["EHVI"],
        bins=[0, 40, 55, 70, 100],
        labels=["Low", "Moderate", "High", "Critical"],
    )
    return df.sort_values("EHVI", ascending=False).reset_index(drop=True)


# ── 2. Awareness Deficit Analysis (EAD) ─────────────────────────────────────
def generate_awareness_data() -> pd.DataFrame:
    """
    Simulates 420 survey respondents across 5 demographic groups.
    Ecological Awareness Deficit (EAD) = 100 - Awareness_Score
    Categories: Aware (≥65), Semi-aware (40-64), Unconcerned (<40)
    """
    groups = ["Students", "Agricultural Workers", "Urban Professionals",
              "Healthcare Workers", "Rural Communities"]
    group_sizes = [100, 90, 80, 70, 80]
    # Mean awareness by group (healthcare > professionals > students > rural > agri)
    group_means = [55, 38, 62, 70, 40]
    group_sds   = [12, 10, 11,  9, 11]

    rows = []
    for g, sz, mu, sd in zip(groups, group_sizes, group_means, group_sds):
        scores = RNG.normal(mu, sd, sz).clip(0, 100).round(1)
        for s in scores:
            if s >= 65:
                cat = "Aware"
            elif s >= 40:
                cat = "Semi-aware"
            else:
                cat = "Unconcerned"
            rows.append({"Group": g, "Awareness_Score": s,
                         "EAD": round(100 - s, 1), "Category": cat})

    return pd.DataFrame(rows)


# ── 3. Disease Emergence Risk Map ────────────────────────────────────────────
def generate_disease_risk_data() -> pd.DataFrame:
    """
    Hypothetical Zoonotic Disease Emergence Risk Index (ZDERI) per state.
    Combines EHVI with a wildlife-interface score and healthcare access deficit.
    """
    ehvi_df = generate_ehvi_data()

    wildlife_interface = RNG.normal(
        [55,80,75,48,72,35,42,38,68,75,
         52,48,70,50,78,80,72,78,65,32,
         40,70,45,50,70,45,65,52,10,55], 8, len(STATES)
    ).clip(10, 100)

    healthcare_deficit = RNG.normal(
        [42,70,55,75,60,22,38,35,28,68,
         32,20,62,38,58,60,52,58,55,35,
         65,28,30,40,55,78,40,50,18,48], 7, len(STATES)
    ).clip(5, 100)

    zderi = (
        0.45 * ehvi_df["EHVI"].values +
        0.30 * wildlife_interface +
        0.25 * healthcare_deficit
    ).clip(0, 100)

    df = ehvi_df[["State"]].copy()
    df["Wildlife_Interface_Score"] = wildlife_interface.round(1)
    df["Healthcare_Access_Deficit"] = healthcare_deficit.round(1)
    df["ZDERI"] = zderi.round(2)
    df["Risk_Category"] = pd.cut(
        df["ZDERI"],
        bins=[0, 35, 50, 65, 100],
        labels=["Low", "Moderate", "High", "Very High"],
    )

    # Approximate lat/lon centroids for map bubble chart
    coords = {
        "Andhra Pradesh": (15.9, 79.7), "Arunachal Pradesh": (28.2, 94.7),
        "Assam": (26.2, 92.9), "Bihar": (25.1, 85.3),
        "Chhattisgarh": (21.3, 81.9), "Goa": (15.3, 74.0),
        "Gujarat": (22.3, 71.2), "Haryana": (29.1, 76.1),
        "Himachal Pradesh": (31.1, 77.2), "Jharkhand": (23.6, 85.3),
        "Karnataka": (15.3, 75.7), "Kerala": (10.8, 76.3),
        "Madhya Pradesh": (22.9, 78.7), "Maharashtra": (19.7, 75.7),
        "Manipur": (24.7, 93.9), "Meghalaya": (25.5, 91.4),
        "Mizoram": (23.2, 92.9), "Nagaland": (26.2, 94.6),
        "Odisha": (20.9, 84.8), "Punjab": (31.1, 75.3),
        "Rajasthan": (27.0, 74.2), "Sikkim": (27.5, 88.5),
        "Tamil Nadu": (11.1, 78.7), "Telangana": (17.9, 79.0),
        "Tripura": (23.9, 91.9), "Uttar Pradesh": (26.8, 80.9),
        "Uttarakhand": (30.1, 79.1), "West Bengal": (22.9, 87.9),
        "Delhi": (28.7, 77.1), "Jammu & Kashmir": (33.7, 75.3),
    }
    df["Lat"] = df["State"].map(lambda s: coords.get(s, (20, 78))[0])
    df["Lon"] = df["State"].map(lambda s: coords.get(s, (20, 78))[1])
    return df


# ── 4. Timeline – Deforestation / Pollution / Disease Outbreaks ─────────────
def generate_timeline_data() -> pd.DataFrame:
    """
    Annual synthetic panel 2000-2023.
    Deforestation index rises steadily; pollution follows urbanisation curve;
    disease outbreak frequency is modelled with periodic spikes correlated
    with high deforestation + pollution years (with ~2-yr lag).
    """
    years = np.arange(2000, 2024)
    t = np.linspace(0, 1, len(years))

    deforestation = (35 + 30 * t + RNG.normal(0, 2, len(years))).clip(30, 80)
    pollution     = (40 + 35 * t**0.8 + RNG.normal(0, 3, len(years))).clip(35, 90)

    # Outbreak index: base + lagged deforestation + noise + pandemic spike
    base_outbreak = 10 + 18 * t
    lag_effect    = np.concatenate([[0, 0], 0.25 * deforestation[:-2]])
    pandemic_bump = np.where((years >= 2020) & (years <= 2022), 22, 0)
    outbreak_freq = (base_outbreak + lag_effect + pandemic_bump
                     + RNG.normal(0, 2.5, len(years))).clip(5, 100)

    return pd.DataFrame({
        "Year": years,
        "Deforestation_Index": deforestation.round(2),
        "Pollution_Index": pollution.round(2),
        "Outbreak_Frequency_Index": outbreak_freq.round(2),
    })


# ── 5. Human Rights Impact Panel ────────────────────────────────────────────
def generate_rights_impact_data() -> pd.DataFrame:
    """
    Deficit scores (0-100, higher = worse) for five rights dimensions
    across six state-level typologies.
    """
    typologies = [
        "High Pollution\nIndustrial Belt",
        "Deforested\nTribial Hinterland",
        "Climate-stressed\nArid Region",
        "Dense Urban\nMetropolis",
        "Coastal Flood-prone\nZone",
        "Hill-state\nRelatively Stable",
    ]
    dimensions = [
        "Right to Health",
        "Access to Clean Water",
        "Nutritional Security",
        "Sanitation Access",
        "Biodiversity & Livelihood",
    ]
    # Manually tuned to tell a coherent story
    scores = np.array([
        [78, 65, 70, 60, 55],   # Industrial Belt
        [65, 58, 72, 55, 82],   # Tribal hinterland – biodiversity loss high
        [62, 75, 68, 50, 48],   # Arid – water crisis dominant
        [70, 52, 48, 62, 30],   # Metropolis – sanitation & health stressed
        [68, 70, 58, 65, 72],   # Coastal – multi-dimensional
        [32, 28, 35, 30, 25],   # Hill state – relatively better
    ]) + RNG.normal(0, 3, (6, 5))
    scores = scores.clip(10, 95)

    rows = []
    for i, typ in enumerate(typologies):
        for j, dim in enumerate(dimensions):
            rows.append({"Typology": typ, "Dimension": dim,
                         "Deficit_Score": round(scores[i, j], 1)})
    return pd.DataFrame(rows)


# ── 6. Correlation matrix (EHVI sub-indicators) ─────────────────────────────
def generate_correlation_data() -> pd.DataFrame:
    """Returns wide-format EHVI data suitable for a correlation heatmap."""
    df = generate_ehvi_data()
    cols = ["Air_Pollution_Index", "Deforestation_Rate", "Climate_Stress",
            "Population_Density_Score", "Awareness_Score", "EHVI"]
    return df[cols]


# ── 7. Radar chart data ──────────────────────────────────────────────────────
def generate_radar_data() -> dict:
    """
    Returns multi-state radar data for 5 indicator dimensions.
    Selects 6 representative states for readability.
    """
    selected = ["Uttar Pradesh", "Delhi", "Kerala",
                 "Meghalaya", "Maharashtra", "Rajasthan"]
    df = generate_ehvi_data().set_index("State")
    cols = ["Air_Pollution_Index", "Deforestation_Rate", "Climate_Stress",
            "Population_Density_Score", "Awareness_Score"]
    return {s: df.loc[s, cols].tolist() for s in selected if s in df.index}


# ── Convenience: load all at once ────────────────────────────────────────────
def load_all():
    return {
        "ehvi":        generate_ehvi_data(),
        "awareness":   generate_awareness_data(),
        "disease_risk": generate_disease_risk_data(),
        "timeline":    generate_timeline_data(),
        "rights":      generate_rights_impact_data(),
        "correlation": generate_correlation_data(),
        "radar":       generate_radar_data(),
    }
