
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Banking Fraud Monitoring",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
    color: #172b4d;
}

[data-testid="stSidebar"] {
    background-color: #10243e;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #10243e;
    margin-bottom: 0px;
}

.subtitle {
    color: #66758a;
    font-size: 15px;
    margin-bottom: 25px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 3px 12px rgba(20, 40, 70, 0.06);
}

.metric-label {
    font-size: 14px;
    color: #66758a;
    font-weight: 600;
}

.metric-value {
    font-size: 30px;
    font-weight: 800;
    color: #10243e;
    margin-top: 7px;
}

.section-title {
    color: #10243e;
    font-size: 21px;
    font-weight: 750;
    margin-top: 15px;
    margin-bottom: 12px;
}

div[data-testid="stDataFrame"] {
    background: white;
    border-radius: 10px;
}

.stButton button {
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():
    alerts = pd.read_csv(BASE_DIR / "suspicious_activity_report.csv")
    risk = pd.read_csv(BASE_DIR / "account_risk_summary.csv")
    transactions = pd.read_csv(BASE_DIR / "cleaned_transactions.csv")
    return alerts, risk, transactions

try:
    alerts, risk, transactions = load_data()
except FileNotFoundError as e:
    st.error(f"Required CSV file not found: {e}")
    st.info("Make sure all three CSV files are in the Mission-4 folder.")
    st.stop()

# ---------------- SIDEBAR ----------------

st.sidebar.title("🏦 BANK MONITOR")
st.sidebar.markdown("---")
st.sidebar.caption("SUSPICIOUS ACTIVITY DETECTION")

st.sidebar.markdown("""
**Mission 04**

Banking Transaction Monitoring

AI-assisted rule-based risk analysis
""")

st.sidebar.markdown("---")
st.sidebar.success("Detection Engine: Active")
st.sidebar.caption("Local monitoring dashboard")

# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">Banking Suspicious Activity Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Real-time style monitoring | Transaction analysis | Risk intelligence</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------- KPI METRICS ----------------

total_transactions = len(transactions)
total_alerts = len(alerts)

high_alerts = len(
    alerts[alerts["risk_category"] == "High"]
)

medium_alerts = len(
    alerts[alerts["risk_category"] == "Medium"]
)

low_alerts = len(
    alerts[alerts["risk_category"] == "Low"]
)

flagged_accounts = alerts["account_id"].nunique()

c1, c2, c3, c4 = st.columns(4)

def metric_card(column, label, value):
    column.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value:,}</div>
    </div>
    """, unsafe_allow_html=True)

metric_card(c1, "TRANSACTION RECORDS", total_transactions)
metric_card(c2, "ALERT RECORDS", total_alerts)
metric_card(c3, "HIGH-RISK ALERTS", high_alerts)
metric_card(c4, "FLAGGED ACCOUNTS", flagged_accounts)

st.write("")

# ---------------- RISK ANALYSIS ----------------

st.markdown(
    '<div class="section-title">Risk Analysis Overview</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

with left:
    risk_counts = (
        alerts["risk_category"]
        .value_counts()
        .reindex(["High", "Medium", "Low"], fill_value=0)
        .reset_index()
    )

    risk_counts.columns = ["Risk Category", "Alert Count"]

    fig1 = px.pie(
        risk_counts,
        names="Risk Category",
        values="Alert Count",
        hole=0.58,
        title="Alert Distribution by Risk",
        color="Risk Category",
        color_discrete_map={
            "High": "#e63946",
            "Medium": "#f4a261",
            "Low": "#2a9d8f"
        }
    )

    fig1.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white",
        font_color="#172b4d",
        legend_title_text="Risk Level",
        margin=dict(t=60, b=20, l=20, r=20)
    )

    st.plotly_chart(fig1, use_container_width=True)

with right:
    rule_counts = (
        alerts["detection_rule"]
        .value_counts()
        .reset_index()
    )

    rule_counts.columns = ["Detection Rule", "Alert Count"]

    fig2 = px.bar(
        rule_counts,
        x="Detection Rule",
        y="Alert Count",
        text="Alert Count",
        title="Alerts by Detection Rule",
        color="Alert Count",
        color_continuous_scale=["#9bbce5", "#174a7e"]
    )

    fig2.update_traces(textposition="outside")

    fig2.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white",
        font_color="#172b4d",
        coloraxis_showscale=False,
        xaxis_title="Detection Rule",
        yaxis_title="Number of Alerts",
        margin=dict(t=60, b=30, l=20, r=20)
    )

    st.plotly_chart(fig2, use_container_width=True)

# ---------------- ACCOUNT RISK ----------------

st.divider()

st.markdown(
    '<div class="section-title">Account-Level Risk Summary</div>',
    unsafe_allow_html=True
)

if "overall_risk" in risk.columns:
    risk_order = {"High": 0, "Medium": 1, "Low": 2}
    risk_display = risk.copy()
    risk_display["_order"] = risk_display["overall_risk"].map(risk_order)
    risk_display = risk_display.sort_values(
        ["_order", "total_alerts"],
        ascending=[True, False]
    ).drop(columns="_order")
else:
    risk_display = risk

st.dataframe(
    risk_display,
    use_container_width=True,
    hide_index=True
)

# ---------------- ALERT INVESTIGATION ----------------

st.divider()

st.markdown(
    '<div class="section-title">Suspicious Transaction Investigation</div>',
    unsafe_allow_html=True
)

f1, f2 = st.columns(2)

with f1:
    selected_risk = st.selectbox(
        "Select Risk Category",
        ["All", "High", "Medium", "Low"]
    )

with f2:
    selected_rule = st.selectbox(
        "Select Detection Rule",
        ["All"] + sorted(alerts["detection_rule"].dropna().unique().tolist())
    )

filtered = alerts.copy()

if selected_risk != "All":
    filtered = filtered[
        filtered["risk_category"] == selected_risk
    ]

if selected_rule != "All":
    filtered = filtered[
        filtered["detection_rule"] == selected_rule
    ]

st.caption(f"Displaying {len(filtered)} matching alert records")

st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True
)

st.download_button(
    label="⬇ Download Filtered Alerts CSV",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_suspicious_alerts.csv",
    mime="text/csv"
)

# ---------------- FOOTER ----------------

st.divider()

st.info(
    "Important: These alerts identify transactions requiring further investigation. "
    "An alert does not independently establish fraudulent activity."
)

st.caption("Mission 04 | Banking Suspicious Activity Detection Engine")