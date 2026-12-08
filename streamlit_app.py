import io
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------------------------
# 1. PAGE SETUP
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Risk Responsibility vs. Vulnerability Dashboard",
    page_icon="⚖️",
    layout="wide",
)
st.markdown(
    """
    <style>
    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] > div {
        font-size: 1.45rem;
        white-space: normal;
        overflow: visible;
        text-overflow: clip;
        line-height: 1.25;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# 2. LOAD THE PROVIDED DATA (168 rows: 7 actors x 24 risks)
# ---------------------------------------------------------------------------
RAW_CSV = """actor,risk,responsibility,vulnerability,gap,note
AI Developer (General-purpose),Competitive dynamics,5,5,0,
AI Developer (General-purpose),Weapons & cyberattacks,5,4,1,
AI Developer (General-purpose),Multi-agent risks,5,4,1,
AI Developer (General-purpose),Loss of privacy,5,4,1,
AI Developer (General-purpose),Environmental harm,5,4,1,
AI Developer (General-purpose),Dangerous capabilities,5,4,1,
AI Developer (General-purpose),Capability & robustness,5,4,1,
AI Developer (General-purpose),AI security vulnerabilities,5,4,1,
AI Developer (General-purpose),AI misalignment,5,4,1,
AI Developer (General-purpose),Unequal performance,5,3,2,
AI Developer (General-purpose),Transparency & interpretability,5,3,2,
AI Developer (General-purpose),Toxic content,5,3,2,
AI Developer (General-purpose),Loss of human agency,5,3,2,
AI Developer (General-purpose),Loss of consensus reality,5,3,2,
AI Developer (General-purpose),Fraud & scams,5,3,2,
AI Developer (General-purpose),False information,5,3,2,
AI Developer (General-purpose),Discrimination,5,3,2,
AI Developer (General-purpose),AI welfare,5,2,3,
AI Developer (General-purpose),Governance failure,4,4,0,
AI Developer (General-purpose),Power centralization,4,3,1,
AI Developer (General-purpose),Overreliance & unsafe use,4,3,1,
AI Developer (General-purpose),Inequality & unemployment,4,3,1,
AI Developer (General-purpose),Disinformation & influence,4,3,1,
AI Developer (General-purpose),Devaluation of human creativity,4,2.5,1.5,
AI Developer (Specialised),Competitive dynamics,4,4,0,
AI Developer (Specialised),Weapons & cyberattacks,5,5,0,
AI Developer (Specialised),Multi-agent risks,5,4,1,
AI Developer (Specialised),Loss of privacy,4,4,0,
AI Developer (Specialised),Environmental harm,4,3,1,
AI Developer (Specialised),Dangerous capabilities,5,4,1,
AI Developer (Specialised),Capability & robustness,5,4,1,
AI Developer (Specialised),AI security vulnerabilities,5,4,1,
AI Developer (Specialised),AI misalignment,4,4,0,
AI Developer (Specialised),Unequal performance,5,4,1,
AI Developer (Specialised),Transparency & interpretability,4,4,0,
AI Developer (Specialised),Toxic content,4,4,0,
AI Developer (Specialised),Loss of human agency,4,3,1,
AI Developer (Specialised),Loss of consensus reality,4,3,1,
AI Developer (Specialised),Fraud & scams,4,4,0,
AI Developer (Specialised),False information,5,4,1,
AI Developer (Specialised),Discrimination,4,3,1,
AI Developer (Specialised),AI welfare,4,2,2,
AI Developer (Specialised),Governance failure,4,4,0,
AI Developer (Specialised),Power centralization,3,3,0,
AI Developer (Specialised),Overreliance & unsafe use,4,3,1,
AI Developer (Specialised),Inequality & unemployment,3,3,0,
AI Developer (Specialised),Disinformation & influence,4,3,1,
AI Developer (Specialised),Devaluation of human creativity,4,3,1,
AI Deployer,Competitive dynamics,4,4,0,
AI Deployer,Weapons & cyberattacks,4,4,0,
AI Deployer,Multi-agent risks,5,4,1,
AI Deployer,Loss of privacy,4,4,0,
AI Deployer,Environmental harm,5,4,1,
AI Deployer,Dangerous capabilities,4,4,0,
AI Deployer,Capability & robustness,4,4,0,
AI Deployer,AI security vulnerabilities,4,4,0,
AI Deployer,AI misalignment,4,4,0,
AI Deployer,Unequal performance,4,3,1,
AI Deployer,Transparency & interpretability,4,4,0,
AI Deployer,Toxic content,4,3,1,
AI Deployer,Loss of human agency,4,4,0,
AI Deployer,Loss of consensus reality,4,3,1,
AI Deployer,Fraud & scams,4,4,0,
AI Deployer,False information,4,4,0,
AI Deployer,Discrimination,4,3,1,
AI Deployer,AI welfare,4,3,1,
AI Deployer,Governance failure,4,4,0,
AI Deployer,Power centralization,4,3,1,
AI Deployer,Overreliance & unsafe use,4,3,1,
AI Deployer,Inequality & unemployment,4,3,1,
AI Deployer,Disinformation & influence,4,4,0,
AI Deployer,Devaluation of human creativity,4,4,0,
AI Infrastructure Provider,Competitive dynamics,3,3,0,
AI Infrastructure Provider,Weapons & cyberattacks,4,4,0,
AI Infrastructure Provider,Multi-agent risks,3,3,0,
AI Infrastructure Provider,Loss of privacy,4,3,1,
AI Infrastructure Provider,Environmental harm,5,5,0,
AI Infrastructure Provider,Dangerous capabilities,3,4,-1,
AI Infrastructure Provider,Capability & robustness,3,3,0,
AI Infrastructure Provider,AI security vulnerabilities,4,4,0,
AI Infrastructure Provider,AI misalignment,3,3,0,
AI Infrastructure Provider,Unequal performance,2,2,0,
AI Infrastructure Provider,Transparency & interpretability,2,2,0,
AI Infrastructure Provider,Toxic content,2,2,0,
AI Infrastructure Provider,Loss of human agency,3,2,1,
AI Infrastructure Provider,Loss of consensus reality,2,2,0,
AI Infrastructure Provider,Fraud & scams,4,3,1,
AI Infrastructure Provider,False information,2,2,0,
AI Infrastructure Provider,Discrimination,2,2,0,
AI Infrastructure Provider,AI welfare,2,2,0,
AI Infrastructure Provider,Governance failure,3,3,0,
AI Infrastructure Provider,Power centralization,4,3,1,
AI Infrastructure Provider,Overreliance & unsafe use,3,3,0,
AI Infrastructure Provider,Inequality & unemployment,3,2,1,
AI Infrastructure Provider,Disinformation & influence,3,3,0,
AI Infrastructure Provider,Devaluation of human creativity,2,2,0,
AI Governance Actor,Competitive dynamics,5,4,1,
AI Governance Actor,Weapons & cyberattacks,4,4,0,
AI Governance Actor,Multi-agent risks,4,4,0,
AI Governance Actor,Loss of privacy,4,3,1,
AI Governance Actor,Environmental harm,5,4,1,
AI Governance Actor,Dangerous capabilities,5,4,1,
AI Governance Actor,Capability & robustness,4,3,1,
AI Governance Actor,AI security vulnerabilities,4,3,1,
AI Governance Actor,AI misalignment,4,4,0,
AI Governance Actor,Unequal performance,4,3,1,
AI Governance Actor,Transparency & interpretability,4,4,0,
AI Governance Actor,Toxic content,4,3,1,
AI Governance Actor,Loss of human agency,4,4,0,
AI Governance Actor,Loss of consensus reality,4,4,0,
AI Governance Actor,Fraud & scams,4,3,1,
AI Governance Actor,False information,4,4,0,
AI Governance Actor,Discrimination,4,3,1,
AI Governance Actor,AI welfare,2,4,-2,
AI Governance Actor,Governance failure,5,5,0,
AI Governance Actor,Power centralization,5,4,1,
AI Governance Actor,Overreliance & unsafe use,4,4,0,
AI Governance Actor,Inequality & unemployment,5,3,2,
AI Governance Actor,Disinformation & influence,4,4,0,
AI Governance Actor,Devaluation of human creativity,4,3,1,
AI User,Competitive dynamics,2,4,-2,
AI User,Weapons & cyberattacks,3,5,-2,
AI User,Multi-agent risks,3,5,-2,
AI User,Loss of privacy,3,5,-2,
AI User,Environmental harm,3,5,-2,
AI User,Dangerous capabilities,2,5,-3,
AI User,Capability & robustness,3,5,-2,
AI User,AI security vulnerabilities,2,5,-3,
AI User,AI misalignment,2,5,-3,
AI User,Unequal performance,2,5,-3,
AI User,Transparency & interpretability,2,5,-3,
AI User,Toxic content,2,5,-3,
AI User,Loss of human agency,3,5,-2,
AI User,Loss of consensus reality,3,5,-2,
AI User,Fraud & scams,3,5,-2,
AI User,False information,3,5,-2,
AI User,Discrimination,3,5,-2,
AI User,AI welfare,2,3,-1,
AI User,Governance failure,2,5,-3,
AI User,Power centralization,2,5,-3,
AI User,Overreliance & unsafe use,4,5,-1,
AI User,Inequality & unemployment,2,5,-3,
AI User,Disinformation & influence,3,5,-2,
AI User,Devaluation of human creativity,2,5,-3,
Affected Stakeholder,Competitive dynamics,,,,Not rated in source table
Affected Stakeholder,Weapons & cyberattacks,3,5,-2,
Affected Stakeholder,Multi-agent risks,2,5,-3,
Affected Stakeholder,Loss of privacy,2,5,-3,
Affected Stakeholder,Environmental harm,2,5,-3,
Affected Stakeholder,Dangerous capabilities,2,5,-3,
Affected Stakeholder,Capability & robustness,2,5,-3,
Affected Stakeholder,AI security vulnerabilities,2,4,-2,
Affected Stakeholder,AI misalignment,2,5,-3,
Affected Stakeholder,Unequal performance,2,5,-3,
Affected Stakeholder,Transparency & interpretability,2,5,-3,
Affected Stakeholder,Toxic content,1,5,-4,
Affected Stakeholder,Loss of human agency,3,5,-2,
Affected Stakeholder,Loss of consensus reality,2,5,-3,
Affected Stakeholder,Fraud & scams,2,5,-3,
Affected Stakeholder,False information,2,5,-3,
Affected Stakeholder,Discrimination,2,5,-3,
Affected Stakeholder,AI welfare,2,3,-1,
Affected Stakeholder,Governance failure,2,5,-3,
Affected Stakeholder,Power centralization,2,5,-3,
Affected Stakeholder,Overreliance & unsafe use,2.5,5,-2.5,
Affected Stakeholder,Inequality & unemployment,2,5,-3,
Affected Stakeholder,Disinformation & influence,3,5,-2,
Affected Stakeholder,Devaluation of human creativity,3,5,-2,"""

df = pd.read_csv(io.StringIO(RAW_CSV))
df["note"] = df["note"].fillna("")

# Added context from Saeri et al. (2025/2026), Figure 1 (p. 9):
# Risk order by mean severity (1 = highest mean risk, 23 = lowest, 24 = omitted from Fig. 1)
RISK_SEVERITY_RANK = {
    "Dangerous capabilities": 1,
    "Competitive dynamics": 2,
    "Weapons & cyberattacks": 3,
    "Power centralization": 4,
    "False information": 5,
    "Inequality & unemployment": 6,
    "Governance failure": 7,
    "Disinformation & influence": 8,
    "Environmental harm": 9,
    "AI security vulnerabilities": 10,
    "Loss of consensus reality": 11,
    "Loss of privacy": 12,
    "Discrimination": 13,
    "Devaluation of human creativity": 14,
    "Loss of human agency": 15,
    "Capability & robustness": 16,
    "Fraud & scams": 17,
    "AI misalignment": 18,
    "Multi-agent risks": 19,
    "Overreliance & unsafe use": 20,
    "Unequal performance": 21,
    "Transparency & interpretability": 22,
    "Toxic content": 23,
    "AI welfare": 24,
}

# Added context from Saeri et al. (2025/2026), Figure 1 (p. 9): 2025-2030 catastrophic risk
RISK_SEVERITY_CONTEXT = {
    "Dangerous capabilities": "**Article Severity Context:** Ranked **#1 of 23** in mean severity | Catastrophic risk: **22%** Business as Usual → **12%** with Pragmatic Mitigations.",
    "Competitive dynamics": "**Article Severity Context:** Ranked **#2 of 23** in mean severity | Catastrophic risk: **17%** Business as Usual → **7%** with Pragmatic Mitigations.",
    "Weapons & cyberattacks": "**Article Severity Context:** Ranked **#3 of 23** in mean severity | Catastrophic risk: **21%** Business as Usual → **12%** with Pragmatic Mitigations.",
    "Power centralization": "**Article Severity Context:** Ranked **#4 of 23** in mean severity | Catastrophic risk: **18%** Business as Usual → **11%** with Pragmatic Mitigations.",
    "False information": "**Article Severity Context:** Ranked **#5 of 23** in mean severity | Catastrophic risk: **13%** Business as Usual → **7%** with Pragmatic Mitigations.",
    "Inequality & unemployment": "**Article Severity Context:** Ranked **#6 of 23** in mean severity | Catastrophic risk: **17%** Business as Usual → **11%** with Pragmatic Mitigations.",
    "Governance failure": "**Article Severity Context:** Ranked **#7 of 23** in mean severity | Catastrophic risk: **14%** Business as Usual → **7%** with Pragmatic Mitigations.",
    "Disinformation & influence": "**Article Severity Context:** Ranked **#8 of 23** in mean severity | Catastrophic risk: **13%** Business as Usual → **7%** with Pragmatic Mitigations.",
    "Environmental harm": "**Article Severity Context:** Ranked **#9 of 23** in mean severity | Catastrophic risk: **17%** Business as Usual → **12%** with Pragmatic Mitigations.",
    "AI security vulnerabilities": "**Article Severity Context:** Ranked **#10 of 23** in mean severity | Catastrophic risk: **16%** Business as Usual → **9%** with Pragmatic Mitigations.",
    "Loss of consensus reality": "**Article Severity Context:** Ranked **#11 of 23** in mean severity | Catastrophic risk: **13%** Business as Usual → **7%** with Pragmatic Mitigations.",
    "Loss of privacy": "**Article Severity Context:** Ranked **#12 of 23** in mean severity | Catastrophic risk: **11%** Business as Usual → **7%** with Pragmatic Mitigations.",
    "Discrimination": "**Article Severity Context:** Ranked **#13 of 23** in mean severity | Catastrophic risk: **9%** Business as Usual → **6%** with Pragmatic Mitigations.",
    "Devaluation of human creativity": "**Article Severity Context:** Ranked **#14 of 23** in mean severity | Catastrophic risk: **9%** Business as Usual → **6%** with Pragmatic Mitigations.",
    "Loss of human agency": "**Article Severity Context:** Ranked **#15 of 23** in mean severity | Catastrophic risk: **11%** Business as Usual → **7%** with Pragmatic Mitigations.",
    "Capability & robustness": "**Article Severity Context:** Ranked **#16 of 23** in mean severity | Catastrophic risk: **11%** Business as Usual → **7%** with Pragmatic Mitigations.",
    "Fraud & scams": "**Article Severity Context:** Ranked **#17 of 23** in mean severity | Catastrophic risk: **11%** Business as Usual → **9%** with Pragmatic Mitigations.",
    "AI misalignment": "**Article Severity Context:** Ranked **#18 of 23** in mean severity | Catastrophic risk: **17%** Business as Usual → **9%** with Pragmatic Mitigations.",
    "Multi-agent risks": "**Article Severity Context:** Ranked **#19 of 23** in mean severity | Catastrophic risk: **12%** Business as Usual → **6%** with Pragmatic Mitigations.",
    "Overreliance & unsafe use": "**Article Severity Context:** Ranked **#20 of 23** in mean severity | Catastrophic risk: **11%** Business as Usual → **7%** with Pragmatic Mitigations.",
    "Unequal performance": "**Article Severity Context:** Ranked **#21 of 23** in mean severity | Catastrophic risk: **9%** Business as Usual → **5%** with Pragmatic Mitigations.",
    "Transparency & interpretability": "**Article Severity Context:** Ranked **#22 of 23** in mean severity | Catastrophic risk: **8%** Business as Usual → **5%** with Pragmatic Mitigations.",
    "Toxic content": "**Article Severity Context:** Ranked **#23 of 23** (lowest mean severity) | Catastrophic risk: **10%** Business as Usual → **8%** with Pragmatic Mitigations.",
    "AI welfare": "**Article Severity Context:** **Omitted from main Figures 1–3** due to human/institutional framing limits (not rated as unimportant).",
}

df["severity_rank"] = df["risk"].map(RISK_SEVERITY_RANK)
df["severity_rank_label"] = df["severity_rank"].astype(str).replace("24", "Omitted")

# Clean text labels that preserve exact half-points (2.5, +1.5, -2.5)
df["resp_label"] = df["responsibility"].astype(str).str.replace(r"\.0$", "", regex=True).replace("nan", "N/R")
df["vuln_label"] = df["vulnerability"].astype(str).str.replace(r"\.0$", "", regex=True).replace("nan", "N/R")
df["gap_label"] = df["gap"].astype(str).str.replace(r"\.0$", "", regex=True).replace("nan", "N/R")
df.loc[df["gap"] > 0, "gap_label"] = "+" + df.loc[df["gap"] > 0, "gap_label"]

# Label gap direction for consistent bar colors
df["gap_type"] = "Balanced (Gap = 0)"
df.loc[df["gap"] > 0, "gap_type"] = "More Responsible than Vulnerable (+)"
df.loc[df["gap"] < 0, "gap_type"] = "More Vulnerable than Responsible (-)"
df.loc[df["gap"].isna(), "gap_type"] = "Not rated"

# Lookup lists & dictionaries (replace all if/else blocks)
ACTOR_LIST = [
    "AI Developer (General-purpose)",
    "AI Governance Actor",
    "AI Developer (Specialised)",
    "AI Deployer",
    "AI Infrastructure Provider",
    "AI User",
    "Affected Stakeholder",
]

RISK_ORDER_ALL = list(RISK_SEVERITY_RANK.keys())
RISK_ORDER_MAIN = RISK_ORDER_ALL[:23]

# Default to the 23 main-figure risks to align with Saeri et al. Figures 1–3,
# while keeping all 24 CSV risks one click away.
FILTER_TABLES = {
    "23 Main-Figure Risks": df[df["risk"] != "AI welfare"],
    "All 24 Risks (includes AI welfare)": df,
}

FILTER_RISK_ORDERS = {
    "23 Main-Figure Risks": RISK_ORDER_MAIN,
    "All 24 Risks (includes AI welfare)": RISK_ORDER_ALL,
}

FILTER_STATUS_NOTES = {
    "23 Main-Figure Risks": (
        "Showing the **23 risks** plotted in Saeri et al. Figures 1–3 (excluding *AI welfare*). "
        "Here, **General-Purpose Developers (#1)** and **AI Governance Actors (#2)** lead in responsibility, "
        "matching the article's core claim."
    ),
    "All 24 Risks (includes AI welfare)": (
        "Showing **all 24 risks** (including *AI welfare*). Note: **AI Governance Actors drop to #3** "
        "(behind Specialised Developers) because the provided data records *AI Governance Actor × AI welfare* as "
        "Responsibility **2** / Vulnerability **4** (Gap **-2**), whereas Supplementary File 6 plots **5 / 2**."
    ),
}

ACTOR_NOTES = {
    "AI Developer (General-purpose)": (
        "**Definition:** Creates general-purpose foundation models."
    ),
    "AI Governance Actor": (
        "**Definition:** Creates or enforces laws, regulations, standards, or guidelines for AI. "
    ),
    "AI Developer (Specialised)": (
        "**Definition:** Creates specialized AI systems for specific applications or industries. "
    ),
    "AI Deployer": (
        "**Definition:** Implements AI systems in products or services for internal or external use. "
    ),
    "AI Infrastructure Provider": (
        "**Definition:** Provides compute, cloud infrastructure, and/or data to train and run AI. "
    ),
    "AI User": (
        "**Definition:** Uses or relies on AI systems directly without significant modification. "
    ),
    "Affected Stakeholder": (
        "**Definition:** Members of the public or groups indirectly affected by AI decisions or outputs. "
    ),
}

RISK_NOTES = {
    "Competitive dynamics": (
        "**Missing data notice:** Affected Stakeholder is marked *Not rated in source table* for Competitive dynamics "
        "and is left blank rather than replaced with zero."
    ),
    "Toxic content": (
        "**Severity vs. gap caution:** **-4** for Affected Stakeholders is the largest gap, "
        "yet experts ranked it **#23 of 23** (lowest mean severity) in Figure 1—a reminder that a large gap does not automatically mean the highest severity."
    ),
}

SORT_COLUMNS = {
    "Article Severity Rank (Fig. 1: Highest First)": "severity_rank",
    "Gap (Most Negative First)": "gap",
    "Gap (Most Positive First)": "gap",
    "Responsibility (Highest First)": "responsibility",
    "Vulnerability (Highest First)": "vulnerability",
    "Alphabetical (A–Z)": "risk",
}

SORT_ASCENDING = {
    "Article Severity Rank (Fig. 1: Highest First)": True,
    "Gap (Most Negative First)": True,
    "Gap (Most Positive First)": False,
    "Responsibility (Highest First)": False,
    "Vulnerability (Highest First)": False,
    "Alphabetical (A–Z)": True,
}

# Pink / Blue / Purple Palette (pairs with pale lavender config.toml)
COLOR_RESP = "#3730A3"   # Deep Indigo-Blue (Responsibility / Positive Gap)
COLOR_VULN = "#DB2777"   # Berry Pink (Vulnerability / Negative Gap)
COLOR_ZERO = "#7C7287"   # Muted Lavender-Gray (Balanced)
COLOR_LINE = "#4C1D95"   # Deep Purple (Zero reference line)
COLOR_TEXT = "#1E1B4B"   # Midnight Indigo (Chart text)
HEATMAP_SCALE = ["#9D174D", "#EC4899", "#F7F5FC", "#6366F1", "#1E3A8A"]

GAP_COLORS = {
    "More Responsible than Vulnerable (+)": COLOR_RESP,
    "More Vulnerable than Responsible (-)": COLOR_VULN,
    "Balanced (Gap = 0)": COLOR_ZERO,
    "Not rated": "#E6DFF5",
}

# ---------------------------------------------------------------------------
# 3. SIDEBAR: DATASET SCOPE & SCALE KEY
# ---------------------------------------------------------------------------
st.sidebar.title("Dashboard Controls")

risk_filter = st.sidebar.radio(
    "Dataset Scope:",
    list(FILTER_TABLES.keys()),
)

active_df = FILTER_TABLES[risk_filter].copy()
active_risk_order = FILTER_RISK_ORDERS[risk_filter]

st.sidebar.caption(FILTER_STATUS_NOTES[risk_filter])
st.sidebar.divider()
st.sidebar.caption(
    "**Scale:** Expert medians from 1 (Not at all) to 5 (Primarily responsible / Extremely vulnerable). "
    "Gap = Responsibility − Vulnerability."
)


# ---------------------------------------------------------------------------
# 4. MAIN TITLE & 3-LEVEL TABS
# ---------------------------------------------------------------------------
st.title("AI Risk: Responsibility vs. Vulnerability")
st.caption(
    "Based on Saeri et al. (2025/2026), *Prioritization of Risks from Artificial Intelligence: "
    "A Delphi Study of 272 International Experts* (2025–2030 forecast horizon)."
)

tab1, tab2, tab3 = st.tabs([
    "Level 1: All Actors (Overview)",
    "Level 2: One Actor (All Risks)",
    "Level 3: One Risk (All Actors)",
])

# ---------------------------------------------------------------------------
# 5. LEVEL 1 TAB: ALL ACTORS (ECOSYSTEM OVERVIEW)
# ---------------------------------------------------------------------------
with tab1:
    st.header("Level 1: Ecosystem Overview — All 7 Actors")
    st.info(
        "**Description:** This overview summarizes 272 AI experts' median ratings "
        "(1 = not at all, 5 = primary/extreme) across the selected AI risks for all seven ecosystem actors, "
        "along with the gap between them (responsibility minus vulnerability).\n\n"
        "**What to notice:** General-purpose developers and governance actors hold the highest responsibility "
        "(positive gaps in blue), while AI users and the broader public (affected stakeholders) face the highest "
        "vulnerability (deep negative gaps in pink)—creating misaligned incentives when those controlling risks "
        "do not bear most of the harm."
    )

    actor_summary = active_df.groupby("actor", as_index=False).agg(
        rated_risks=("gap", "count"),
        avg_responsibility=("responsibility", "mean"),
        avg_vulnerability=("vulnerability", "mean"),
        avg_gap=("gap", "mean"),
    )
    actor_summary = actor_summary.sort_values("avg_gap", ascending=False)

    actor_summary["gap_type"] = "Balanced (Gap = 0)"
    actor_summary.loc[actor_summary["avg_gap"] > 0, "gap_type"] = "More Responsible than Vulnerable (+)"
    actor_summary.loc[actor_summary["avg_gap"] < 0, "gap_type"] = "More Vulnerable than Responsible (-)"

    # Summary cards rounded to 1 decimal place to avoid implying false precision
    col_k1, col_k2, col_k3 = st.columns([1, 1.8, 1.3])
    col_k1.metric("Rated Actor–Risk Pairs", f"{int(active_df['gap'].notna().sum())} / {len(active_df)}")
    col_k1.caption("1 pair unrated in source table (Affected Stakeholder × Competitive dynamics).")
    col_k2.metric(
        "Highest Positive Gap Actor",
        actor_summary.iloc[0]["actor"],
        f"{actor_summary.iloc[0]['avg_gap']:+.1f} avg gap (directional)",
    )
    col_k3.metric(
        "Deepest Negative Gap Actor",
        actor_summary.iloc[-1]["actor"],
        f"{actor_summary.iloc[-1]['avg_gap']:+.1f} avg gap (directional)",
    )

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Average Responsibility vs. Vulnerability")
        melted = actor_summary.melt(
            id_vars="actor",
            value_vars=["avg_responsibility", "avg_vulnerability"],
            var_name="Metric",
            value_name="Average Median Rating",
        )
        melted["Metric"] = melted["Metric"].replace(
            {
                "avg_responsibility": "Responsibility (1–5)",
                "avg_vulnerability": "Vulnerability (1–5)",
            }
        )
        fig_rv = px.bar(
            melted,
            x="Average Median Rating",
            y="actor",
            color="Metric",
            barmode="group",
            orientation="h",
            text_auto=".1f",
            color_discrete_map={
                "Responsibility (1–5)": COLOR_RESP,
                "Vulnerability (1–5)": COLOR_VULN,
            },
            category_orders={"actor": actor_summary["actor"].tolist()},
        )
        fig_rv.update_traces(textangle=0, textposition="inside", cliponaxis=False)
        fig_rv.update_layout(
            xaxis_range=[0, 5.6],
            yaxis_title="",
            xaxis_title="Directional Mean of 1–5 Ordinal Medians (equal risk weight)",
            legend_title="",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color=COLOR_TEXT,
            height=420,
        )
        st.plotly_chart(fig_rv, width="stretch")

    with col_right:
        st.subheader("Average Gap (Responsibility − Vulnerability)")
        fig_gap = px.bar(
            actor_summary,
            x="avg_gap",
            y="actor",
            color="gap_type",
            orientation="h",
            text_auto="+.1f",
            color_discrete_map=GAP_COLORS,
            category_orders={"actor": actor_summary["actor"].tolist()},
        )
        fig_gap.add_vline(x=0, line_width=1.5, line_color=COLOR_LINE)
        fig_gap.update_traces(textangle=0, textposition="inside", cliponaxis=False)
        fig_gap.update_layout(
            xaxis_range=[-3.5, 2.2],
            yaxis_title="",
            xaxis_title="← More Vulnerable | More Responsible →",
            showlegend=False,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color=COLOR_TEXT,
            height=420,
        )
        st.plotly_chart(fig_gap, width="stretch")

    st.caption(
        "Averages across 1–5 ordinal medians are rounded to one decimal place "
        "to avoid false precision and treat every risk equally."
    )

    # Heatmap ordered by Article Severity Rank (Fig. 1, p. 9) with symmetric -4 to +4 scale
    st.subheader("Full Ecosystem Gap Matrix — Ordered by Article Severity Rank (Fig. 1)")
    heatmap_table = active_df.pivot(index="risk", columns="actor", values="gap")
    heatmap_table = heatmap_table.reindex(index=active_risk_order, columns=ACTOR_LIST)

    fig_heat = px.imshow(
        heatmap_table,
        text_auto=True,
        color_continuous_scale=HEATMAP_SCALE,
        color_continuous_midpoint=0,
        zmin=-4,
        zmax=4,
        aspect="auto",
        labels={"color": "Gap (R − V)"},
    )
    fig_heat.update_layout(
        height=760,
        xaxis_title="",
        xaxis_tickangle=-35,
        margin=dict(b=140),
        yaxis_title="Highest Mean Severity (Top) → Lowest Mean Severity (Bottom) · Added from Fig. 1",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color=COLOR_TEXT,
    )
    st.plotly_chart(fig_heat, width="stretch")
    st.caption(
        ""
    )

# ---------------------------------------------------------------------------
# 6. LEVEL 2 TAB: ONE ACTOR ACROSS ALL RISKS
# ---------------------------------------------------------------------------
with tab2:
    st.header("Level 2: Actor Deep Dive — One Actor Across All Risks")
    st.info(
        "**Description:** This view breaks down one actor's exact expert-median ratings across the selected AI risks "
        "(1–5 scale), with responsibility extending left in blue and vulnerability extending right in pink.\n\n"
        "**What to notice:** See whether this actor's bars tilt consistently toward responsibility (left) or "
        "exposure to harm (right), and look for standout risks where their balance shifts or data is unrated."
    )

    col_sel1, col_sel2 = st.columns(2)
    with col_sel1:
        selected_actor = st.selectbox("Select an Actor:", ACTOR_LIST)
    with col_sel2:
        sort_choice = st.selectbox("Sort Risks By:", list(SORT_COLUMNS.keys()))

    st.caption(ACTOR_NOTES[selected_actor])

    actor_df = active_df[active_df["actor"] == selected_actor].copy()
    actor_df = actor_df.sort_values(
        SORT_COLUMNS[sort_choice],
        ascending=SORT_ASCENDING[sort_choice],
        na_position="last",
    )

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Rated Risks", f"{int(actor_df['gap'].notna().sum())} / {len(actor_df)}")
    m2.metric("Directional Mean Resp.", f"{actor_df['responsibility'].mean():.1f}")
    m3.metric("Directional Mean Vuln.", f"{actor_df['vulnerability'].mean():.1f}")
    m4.metric("Directional Mean Gap", f"{actor_df['gap'].mean():+.1f}")

    plot_df = actor_df.iloc[::-1].copy()
    plot_df["resp_plot_label"] = plot_df["resp_label"].replace("N/R", "")
    plot_df["vuln_plot_label"] = plot_df["vuln_label"].replace("N/R", "Not rated")

    fig_div = go.Figure()
    fig_div.add_trace(
        go.Bar(
            y=plot_df["risk"],
            x=-plot_df["responsibility"].fillna(0),
            name="← Responsibility (1–5)",
            orientation="h",
            marker_color=COLOR_RESP,
            text=plot_df["resp_plot_label"],
            textposition="outside",
        )
    )
    fig_div.add_trace(
        go.Bar(
            y=plot_df["risk"],
            x=plot_df["vulnerability"].fillna(0),
            name="Vulnerability (1–5) →",
            orientation="h",
            marker_color=COLOR_VULN,
            text=plot_df["vuln_plot_label"],
            textposition="outside",
        )
    )
    fig_div.add_vline(x=0, line_width=1.5, line_color=COLOR_LINE)
    fig_div.update_layout(
        title=f"Diverging Responsibility vs. Vulnerability: {selected_actor}",
        barmode="overlay",
        xaxis_range=[-5.9, 5.9],
        xaxis_tickvals=[-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5],
        xaxis_ticktext=["5", "4", "3", "2", "1", "0", "1", "2", "3", "4", "5"],
        xaxis_title="← Exact Expert-Median Responsibility (1–5)   |   Exact Expert-Median Vulnerability (1–5) →",
        yaxis_title="",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color=COLOR_TEXT,
        height=740,
    )
    st.plotly_chart(fig_div, width="stretch")
    st.caption(
        "**Consensus reminder:** Unlike Supplementary File 6 of the paper, the provided "
        "data file contains medians only"
    )

    st.subheader("Source Data Table")
    st.dataframe(
        actor_df[["severity_rank_label", "risk", "resp_label", "vuln_label", "gap_label", "note"]].rename(
            columns={
                "severity_rank_label": "Fig. 1 Rank",
                "risk": "Risk",
                "resp_label": "Responsibility",
                "vuln_label": "Vulnerability",
                "gap_label": "Gap (R − V)",
                "note": "Note",
            }
        ),
        width="stretch",
        hide_index=True,
    )

# ---------------------------------------------------------------------------
# 7. LEVEL 3 TAB: ONE RISK ACROSS ALL 7 ACTORS
# ---------------------------------------------------------------------------
with tab3:
    st.header("Level 3: Risk Cross-Section — One Risk Across All 7 Actors")
    st.info(
        "**Description:** This cross-section isolates a single AI risk and compares exact expert-median "
        "responsibility (blue), vulnerability (pink), and the resulting gap across all seven actor groups (1–5 scale).\n\n"
        "**What to notice:** Compare who is expected to prevent this threat versus who absorbs its impact, "
        "and check whether this risk mirrors the ecosystem's overall mismatch or shows exceptions "
        "(such as infrastructure providers on environmental harm)."
    )

    selected_risk = st.selectbox(
        "Select an AI Risk (ordered by Figure 1 severity rank):",
        active_risk_order,
    )

    st.caption(RISK_SEVERITY_CONTEXT[selected_risk])
    st.caption(
        RISK_NOTES.get(
            selected_risk,
            "All 7 actors are rated on a 1–5 expert-median scale for this risk in the source table.",
        )
    )

    risk_df = active_df[active_df["risk"] == selected_risk].copy()
    risk_df["actor"] = pd.Categorical(risk_df["actor"], categories=ACTOR_LIST, ordered=True)
    risk_df = risk_df.sort_values("actor")

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader(f"Responsibility vs. Vulnerability: {selected_risk}")
        risk_melted = risk_df.melt(
            id_vars="actor",
            value_vars=["responsibility", "vulnerability"],
            var_name="Metric",
            value_name="Expert Median Rating",
        )
        risk_melted["Metric"] = risk_melted["Metric"].replace(
            {
                "responsibility": "Responsibility (1–5)",
                "vulnerability": "Vulnerability (1–5)",
            }
        )
        fig_risk_rv = px.bar(
            risk_melted,
            x="Expert Median Rating",
            y="actor",
            color="Metric",
            barmode="group",
            orientation="h",
            text_auto=True,
            color_discrete_map={
                "Responsibility (1–5)": COLOR_RESP,
                "Vulnerability (1–5)": COLOR_VULN,
            },
            category_orders={"actor": ACTOR_LIST},
        )
        fig_risk_rv.update_traces(textangle=0, textposition="inside", cliponaxis=False)
        fig_risk_rv.update_layout(
            xaxis_range=[0, 5.6],
            xaxis_dtick=1,
            yaxis_title="",
            xaxis_title="Exact Expert-Median Rating (1–5 scale)",
            legend_title="",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color=COLOR_TEXT,
            height=440,
        )
        st.plotly_chart(fig_risk_rv, width="stretch")

    with col_right:
        st.subheader(f"Exact Gap (R − V): {selected_risk}")
        fig_risk_gap = px.bar(
            risk_df,
            x="gap",
            y="actor",
            color="gap_type",
            orientation="h",
            text="gap_label",
            color_discrete_map=GAP_COLORS,
            category_orders={"actor": ACTOR_LIST},
        )
        fig_risk_gap.add_vline(x=0, line_width=1.5, line_color=COLOR_LINE)
        fig_risk_gap.update_traces(textposition="outside")
        fig_risk_gap.update_layout(
            xaxis_range=[-4.8, 3.8],
            xaxis_dtick=1,
            yaxis_title="",
            xaxis_title="Gap (Responsibility − Vulnerability)",
            showlegend=False,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color=COLOR_TEXT,
            height=440,
        )
        st.plotly_chart(fig_risk_gap, width="stretch")

    st.subheader(f"Exact Source Table for {selected_risk}")
    st.dataframe(
        risk_df[["actor", "resp_label", "vuln_label", "gap_label", "note"]].rename(
            columns={
                "actor": "Actor",
                "resp_label": "Responsibility",
                "vuln_label": "Vulnerability",
                "gap_label": "Gap (R − V)",
                "note": "Note",
            }
        ),
        width="stretch",
        hide_index=True,
    )

# ---------------------------------------------------------------------------
# 8. INTERPRETATION LIMITS, DIFFERENCES FROM ARTICLE & ADDED DATA
# ---------------------------------------------------------------------------
st.divider()
with st.expander("Limitations, Missing Data & Added Context", expanded=True):
    st.markdown(
        """
- **Why *AI welfare* is excluded by default (and why Governance Actors shift ranks):** Saeri et al. omitted *AI welfare* from main Figures 1–3 because experts found the human/institutional harm rubric inconsistent for AI systems. Under the 23 main-figure risks tab, **General-Purpose Developers (#1)** and **AI Governance Actors (#2)** hold the highest responsibility. Under the **All 24 risks** filter, Specialised Developers edge out Governance Actors (#2 vs. #3) solely because the provided data lists *AI Governance Actor × AI welfare* as Responsibility `2` / Vulnerability `4` (Gap `-2`), whereas Supplementary File 6 of the PDF plots `5` / `2`.
- **Expert consensus vs. disagreement is missing from the data file:** The article emphasizes that experts agreed strongly at extremes (**81%** consensus at vulnerability `5`) but diverged in the middle (**14%** at vulnerability `3`). Because the provided data contains only medians, a `3` looks visually similar to a `5`.
- **Avoiding false precision on ordinal scales:** Individual ratings are 1–5 ordinal expert medians. Level 1 and Level 2 summary averages are shown to one decimal place as comparisons only—not exact interval measurements.
- **Equal risk weighting vs. real-world severity:** Level 1 actor averages weight every risk equally. To avoid obscuring severity, the Level 1 heatmap and Level 2/3 defaults order risks by **Article Severity Rank** (added from Saeri et al., Figure 1, p. 9). This makes clear that the largest single gap (`-4` for Affected Stakeholders on *Toxic content*) occurs on the **lowest-severity risk (#23)**, rather than top catastrophic threats like *Dangerous capabilities* (#1) or *Weapons & cyberattacks* (#3).
- **Missing cell, minor data file-vs.-PDF discrepancies & added data sources:** `Affected Stakeholder × Competitive dynamics` is blank in the provided data and excluded from averages rather than set to zero. Additionally, the article plots *Competitive dynamics* as Responsibility `2` / Vulnerability `4` and *Capability & robustness* as `1` / `5`, whereas the data file records `2` / `5`, gap `-3`). This dashboard plots the provided data file. Added context in this dashboard comes from Saeri et al. (2025/2026): **Figure 1 (p. 9)** for risk severity ranks and 2025–2030 catastrophic probabilities.
- **Forecast scope:** Ratings summarize subjective 2025–2030 Delphi judgments from 272 specialists (79% Europe/North America, 68% male) rather than empirical measurements.
"""
    )