# app.py
# Customer Retention Action Explorer
# Ironhack Data Analytics Final Project: E-commerce Customer Churn Analysis

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ------------------------------------------------------------
# Page configuration
# ------------------------------------------------------------
st.set_page_config(
    page_title="Customer Retention Action Explorer",
    page_icon="📊",
    layout="wide",
)

# ------------------------------------------------------------
# Design system
# ------------------------------------------------------------
# Soft, presentation-friendly palette inspired by modern product analytics dashboards.
COLORS = {
    "background": "#F7F4EF",
    "surface": "#FFFFFF",
    "surface_soft": "#FBF8F3",
    "border": "#E6DDD2",
    "text": "#24313F",
    "muted_text": "#6F7B85",
    "churn": "#C96A56",       # muted terracotta / coral
    "retained": "#6F97B7",    # muted blue
    "navy": "#24313F",
    "sand": "#D9B46F",
    "sage": "#9BAE8C",
    "danger": "#B8564F",
    "warning": "#D9A85C",
    "success": "#7E9B7C",
    "info_bg": "#EEF3F6",
    "risk_high": "#C96A56",
    "risk_medium": "#D9B46F",
    "risk_low": "#9BAE8C",
}

CHURN_COLOR_MAP = {
    "Churned": COLORS["churn"],
    "Retained": COLORS["retained"],
}

RISK_COLOR_MAP = {
    "Low Risk": COLORS["risk_low"],
    "Medium Risk": COLORS["risk_medium"],
    "High Risk": COLORS["risk_high"],
}

RISK_ORDER = ["Low Risk", "Medium Risk", "High Risk"]
CHURN_ORDER = ["Retained", "Churned"]


# ------------------------------------------------------------
# Custom CSS
# ------------------------------------------------------------
st.markdown(
    f"""
    <style>
        .stApp {{
            background-color: {COLORS['background']};
            color: {COLORS['text']};
        }}

        section[data-testid="stSidebar"] {{
            background-color: #EEE8DF;
            border-right: 1px solid {COLORS['border']};
        }}

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] label {{
            color: {COLORS['text']};
        }}

        /* Softer multiselect chips in the sidebar */
        span[data-baseweb="tag"] {{
            background-color: #D8C7BA !important;
            color: {COLORS['text']} !important;
            border-radius: 999px !important;
            border: 1px solid #C9B5A6 !important;
        }}

        span[data-baseweb="tag"] svg {{
            fill: {COLORS['text']} !important;
        }}

        .block-container {{
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1240px;
        }}

        h1, h2, h3 {{
            color: {COLORS['text']};
            letter-spacing: -0.02em;
        }}

        .hero-card {{
            background: linear-gradient(135deg, #FFFFFF 0%, #F3ECE4 100%);
            border: 1px solid {COLORS['border']};
            border-radius: 22px;
            padding: 1.8rem 2rem;
            margin-bottom: 1.2rem;
            box-shadow: 0 12px 30px rgba(36, 49, 63, 0.07);
        }}

        .hero-title {{
            font-size: 2.55rem;
            font-weight: 800;
            line-height: 1.05;
            margin-bottom: 0.75rem;
            color: {COLORS['text']};
        }}

        .hero-subtitle {{
            font-size: 1.02rem;
            line-height: 1.55;
            max-width: 860px;
            color: {COLORS['muted_text']};
        }}

        .section-card {{
            background-color: {COLORS['surface']};
            border: 1px solid {COLORS['border']};
            border-radius: 18px;
            padding: 1.35rem 1.45rem;
            margin-bottom: 1rem;
            box-shadow: 0 8px 20px rgba(36, 49, 63, 0.045);
        }}

        .kpi-card {{
            background-color: {COLORS['surface']};
            border: 1px solid {COLORS['border']};
            border-radius: 18px;
            padding: 1.1rem 1.1rem 0.95rem 1.1rem;
            min-height: 116px;
            box-shadow: 0 8px 18px rgba(36, 49, 63, 0.045);
        }}

        .kpi-label {{
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: {COLORS['muted_text']};
            margin-bottom: 0.35rem;
        }}

        .kpi-value {{
            font-size: 2rem;
            font-weight: 800;
            color: {COLORS['text']};
            margin-bottom: 0.15rem;
        }}

        .kpi-note {{
            font-size: 0.82rem;
            color: {COLORS['muted_text']};
            line-height: 1.35;
        }}

        .insight-box {{
            border-radius: 18px;
            padding: 1.2rem 1.35rem;
            border: 1px solid {COLORS['border']};
            background: {COLORS['surface']};
            box-shadow: 0 8px 18px rgba(36, 49, 63, 0.045);
        }}

        .status-pill {{
            display: inline-block;
            padding: 0.32rem 0.7rem;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            margin-bottom: 0.75rem;
        }}

        .status-critical {{ background-color: #F2D6D0; color: #8F3F35; }}
        .status-monitor {{ background-color: #F4E4C4; color: #7B5A23; }}
        .status-stable {{ background-color: #DEE8D8; color: #536D4C; }}

        .small-muted {{
            color: {COLORS['muted_text']};
            font-size: 0.9rem;
            line-height: 1.45;
        }}

        div[data-testid="stMetric"] {{
            background-color: {COLORS['surface']};
            border: 1px solid {COLORS['border']};
            border-radius: 18px;
            padding: 1rem;
            box-shadow: 0 8px 18px rgba(36, 49, 63, 0.045);
        }}

        hr {{
            border-color: {COLORS['border']};
            opacity: 0.7;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# Data loading
# ------------------------------------------------------------
@st.cache_data
def load_data(file_path: str) -> pd.DataFrame:
    """Load the cleaned customer churn dataset and add stakeholder-friendly labels."""
    df = pd.read_excel(file_path)

    # Create a stakeholder-friendly churn label.
    df["Churn Status"] = df["Churned"].map({0: "Retained", 1: "Churned"})

    return df


DATA_PATH = "../data/clean/cleaned_ecommerce_customer_churn.xlsx"

try:
    df = load_data(DATA_PATH)
except FileNotFoundError:
    st.error(
        "Dataset not found. Please check that DATA_PATH points to '../data/clean/cleaned_ecommerce_customer_churn.xlsx'."
    )
    st.stop()


# ------------------------------------------------------------
# Helper functions
# ------------------------------------------------------------
def format_number(value: float) -> str:
    """Format large numbers for KPI cards."""
    return f"{value:,.0f}"


def format_percent(value: float) -> str:
    """Format percentage values with one decimal place."""
    return f"{value:.1f}%"


def create_kpi_card(label: str, value: str, note: str = "") -> str:
    """Return a styled KPI card as HTML."""
    return f"""
    <div class="kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-note">{note}</div>
    </div>
    """


def apply_plotly_layout(fig: go.Figure, height: int = 390) -> go.Figure:
    """Apply consistent visual styling to Plotly figures."""
    fig.update_layout(
        height=height,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, Arial, sans-serif", color=COLORS["text"], size=12),
        margin=dict(l=20, r=20, t=35, b=35),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            title=None,
        ),
    )
    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        linecolor=COLORS["border"],
        tickfont=dict(color=COLORS["muted_text"]),
        title_font=dict(color=COLORS["muted_text"]),
    )
    fig.update_yaxes(
        gridcolor="rgba(111,123,133,0.18)",
        zeroline=False,
        tickfont=dict(color=COLORS["muted_text"]),
        title_font=dict(color=COLORS["muted_text"]),
    )
    return fig


def calculate_segment_metrics(data: pd.DataFrame) -> dict:
    """Calculate core metrics for the currently selected segment."""
    return {
        "customers": len(data),
        "churn_rate": data["Churned"].mean() * 100,
        "avg_lifetime_value": data["Lifetime_Value"].mean(),
        "avg_cart_abandonment": data["Cart_Abandonment_Rate"].mean(),
        "avg_login_frequency": data["Login_Frequency"].mean(),
        "avg_session_duration": data["Session_Duration_Avg"].mean(),
        "avg_pages_per_session": data["Pages_Per_Session"].mean(),
        "avg_days_since_purchase": data["Days_Since_Last_Purchase"].mean(),
        "avg_total_purchases": data["Total_Purchases"].mean(),
    }


def build_segment_diagnosis(selected: dict, baseline: dict) -> dict:
    """Create a business-oriented segment diagnosis based on behavior compared to baseline."""
    risk_drivers = []
    actions = []

    if selected["churn_rate"] >= 40:
        health = "Critical Risk"
        health_class = "status-critical"
        summary = "This selected customer group shows materially elevated churn risk and should be treated as a priority retention segment."
    elif selected["churn_rate"] >= 25:
        health = "Monitor Closely"
        health_class = "status-monitor"
        summary = "This segment shows moderate churn risk and should be monitored for early warning signals."
    else:
        health = "Stable / Opportunity"
        health_class = "status-stable"
        summary = "This segment appears comparatively stable and may be better suited for loyalty, upsell, or engagement growth initiatives."

    # Behavioral risk signals compared to the full dataset baseline.
    if selected["avg_cart_abandonment"] > baseline["avg_cart_abandonment"] + 5:
        risk_drivers.append("Cart abandonment is above the overall customer baseline.")
        actions.append("Prioritize abandoned-cart reminder flows and investigate checkout friction.")

    if selected["avg_login_frequency"] < baseline["avg_login_frequency"] - 1:
        risk_drivers.append("Login frequency is below the overall customer baseline.")
        actions.append("Trigger re-engagement nudges for customers with declining platform activity.")

    if selected["avg_session_duration"] < baseline["avg_session_duration"] - 2:
        risk_drivers.append("Average session duration is lower than the overall baseline.")
        actions.append("Review whether the customer journey provides enough relevant content and product discovery value.")

    if selected["avg_pages_per_session"] < baseline["avg_pages_per_session"] - 0.8:
        risk_drivers.append("Pages per session are below the overall baseline.")
        actions.append("Improve product recommendations and discovery paths to increase browsing depth.")

    if selected["avg_days_since_purchase"] > baseline["avg_days_since_purchase"] + 5:
        risk_drivers.append("Customers have been inactive from purchase for longer than the overall baseline.")
        actions.append("Use inactivity-based lifecycle campaigns before churn risk becomes harder to recover.")

    if not risk_drivers:
        risk_drivers.append("No major behavioral warning signal stands out compared to the overall baseline.")

    if not actions:
        actions.extend(
            [
                "Maintain regular engagement and loyalty communication.",
                "Use this segment for retention benchmarking and potential upsell opportunities.",
            ]
        )

    business_interpretation = (
        "The selected segment should be interpreted through behavioral engagement rather than demographics alone. "
        "In this project, churn is more strongly connected to how customers interact with the platform than to who they are statically."
    )

    return {
        "health": health,
        "health_class": health_class,
        "summary": summary,
        "risk_drivers": risk_drivers,
        "actions": actions,
        "business_interpretation": business_interpretation,
    }


# ------------------------------------------------------------
# Sidebar filters
# ------------------------------------------------------------
st.sidebar.markdown("# Filters")
st.sidebar.markdown(
    "<p class='small-muted'>Explore customer groups by risk, churn status, membership maturity, and country.</p>",
    unsafe_allow_html=True,
)

risk_segments = st.sidebar.multiselect(
    "Risk Segment",
    options=RISK_ORDER,
    default=RISK_ORDER,
)

churn_statuses = st.sidebar.multiselect(
    "Churn Status",
    options=CHURN_ORDER,
    default=CHURN_ORDER,
)

membership_options = sorted(df["Membership_Segment"].dropna().unique())
membership_segments = st.sidebar.multiselect(
    "Membership Segment",
    options=membership_options,
    default=membership_options,
)

country_options = sorted(df["Country"].dropna().unique())
countries = st.sidebar.multiselect(
    "Country",
    options=country_options,
    default=country_options,
)

st.sidebar.markdown("---")
st.sidebar.caption("Tip: Select fewer filters to investigate a more specific customer segment.")

filtered_df = df[
    (df["Risk Segment"].isin(risk_segments))
    & (df["Churn Status"].isin(churn_statuses))
    & (df["Membership_Segment"].isin(membership_segments))
    & (df["Country"].isin(countries))
].copy()


# ------------------------------------------------------------
# Header
# ------------------------------------------------------------
st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">Customer Retention Action Explorer</div>
        <div class="hero-subtitle">
            An interactive companion to the Tableau dashboard. While Tableau tells the executive story,
            this Streamlit app helps stakeholders explore customer segments, identify behavioral churn signals,
            and translate insights into retention actions.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# Defensive handling if filters return no data
# ------------------------------------------------------------
if filtered_df.empty:
    st.warning("No customers match the selected filters. Please adjust the sidebar filters.")
    st.stop()


# ------------------------------------------------------------
# KPI calculations
# ------------------------------------------------------------
selected_metrics = calculate_segment_metrics(filtered_df)
baseline_metrics = calculate_segment_metrics(df)
diagnosis = build_segment_diagnosis(selected_metrics, baseline_metrics)

st.markdown("## Selected Segment Overview")

kpi_1, kpi_2, kpi_3, kpi_4, kpi_5 = st.columns(5)

with kpi_1:
    st.markdown(
        create_kpi_card(
            "Customers",
            format_number(selected_metrics["customers"]),
            "Customers matching the current filters",
        ),
        unsafe_allow_html=True,
    )

with kpi_2:
    st.markdown(
        create_kpi_card(
            "Churn Rate",
            format_percent(selected_metrics["churn_rate"]),
            f"Overall baseline: {format_percent(baseline_metrics['churn_rate'])}",
        ),
        unsafe_allow_html=True,
    )

with kpi_3:
    st.markdown(
        create_kpi_card(
            "Avg Lifetime Value",
            format_number(selected_metrics["avg_lifetime_value"]),
            "Average customer value in segment",
        ),
        unsafe_allow_html=True,
    )

with kpi_4:
    st.markdown(
        create_kpi_card(
            "Cart Abandonment",
            format_percent(selected_metrics["avg_cart_abandonment"]),
            "Average abandoned-cart behavior",
        ),
        unsafe_allow_html=True,
    )

with kpi_5:
    st.markdown(
        create_kpi_card(
            "Login Frequency",
            f"{selected_metrics['avg_login_frequency']:.1f}",
            "Average engagement frequency",
        ),
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------
# Segment interpretation and business actions
# ------------------------------------------------------------
st.markdown("## Segment Interpretation")

interpret_col_1, interpret_col_2 = st.columns([1.15, 1])

with interpret_col_1:
    risk_driver_items = "".join(f"<li>{driver}</li>" for driver in diagnosis["risk_drivers"])
    action_items = "".join(f"<li>{action}</li>" for action in diagnosis["actions"][:4])

    st.markdown(
        f"""
        <div class="insight-box">
            <span class="status-pill {diagnosis['health_class']}">{diagnosis['health']}</span>
            <h3 style="margin-top:0;">Recommended Retention Focus</h3>
            <p class="small-muted">{diagnosis['summary']}</p>
            <h4>Main risk signals</h4>
            <ul>{risk_driver_items}</ul>
            <h4>Suggested actions</h4>
            <ul>{action_items}</ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

with interpret_col_2:
    delta_churn = selected_metrics["churn_rate"] - baseline_metrics["churn_rate"]
    delta_cart = selected_metrics["avg_cart_abandonment"] - baseline_metrics["avg_cart_abandonment"]
    delta_login = selected_metrics["avg_login_frequency"] - baseline_metrics["avg_login_frequency"]

    st.markdown(
        f"""
        <div class="insight-box">
            <h3 style="margin-top:0;">How this segment compares</h3>
            <p class="small-muted">Compared with the full customer base:</p>
            <ul>
                <li><b>Churn rate:</b> {delta_churn:+.1f} percentage points</li>
                <li><b>Cart abandonment:</b> {delta_cart:+.1f} percentage points</li>
                <li><b>Login frequency:</b> {delta_login:+.1f} on average</li>
            </ul>
            <p class="small-muted">{diagnosis['business_interpretation']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()


# ------------------------------------------------------------
# Charts
# ------------------------------------------------------------
chart_col_1, chart_col_2 = st.columns(2)

with chart_col_1:
    st.markdown("### Churn Rate by Risk Segment")

    risk_summary = (
        filtered_df.groupby("Risk Segment", as_index=False)
        .agg(churn_rate=("Churned", "mean"), customers=("Churned", "size"))
    )
    risk_summary["churn_rate"] = risk_summary["churn_rate"] * 100
    risk_summary["Risk Segment"] = pd.Categorical(
        risk_summary["Risk Segment"], categories=RISK_ORDER, ordered=True
    )
    risk_summary = risk_summary.sort_values("Risk Segment")

    fig_risk = px.bar(
        risk_summary,
        x="Risk Segment",
        y="churn_rate",
        color="Risk Segment",
        color_discrete_map=RISK_COLOR_MAP,
        text="churn_rate",
        hover_data={"customers": True, "churn_rate": ":.1f"},
        labels={"churn_rate": "Churn Rate (%)", "Risk Segment": "Risk Segment"},
    )
    fig_risk.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig_risk.update_layout(
        showlegend=False,
        yaxis_range=[0, max(55, risk_summary["churn_rate"].max() + 10)],
    )
    fig_risk = apply_plotly_layout(fig_risk)
    st.plotly_chart(fig_risk, use_container_width=True)

with chart_col_2:
    st.markdown("### Cart Abandonment by Churn Status")

    cart_summary = (
        filtered_df.groupby("Churn Status", as_index=False)
        .agg(avg_cart_abandonment=("Cart_Abandonment_Rate", "mean"))
    )
    cart_summary["Churn Status"] = pd.Categorical(
        cart_summary["Churn Status"], categories=CHURN_ORDER, ordered=True
    )
    cart_summary = cart_summary.sort_values("Churn Status")

    fig_cart = px.bar(
        cart_summary,
        x="Churn Status",
        y="avg_cart_abandonment",
        color="Churn Status",
        color_discrete_map=CHURN_COLOR_MAP,
        text="avg_cart_abandonment",
        labels={
            "avg_cart_abandonment": "Avg Cart Abandonment Rate (%)",
            "Churn Status": "Churn Status",
        },
    )
    fig_cart.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig_cart.update_layout(showlegend=False)
    fig_cart = apply_plotly_layout(fig_cart)
    st.plotly_chart(fig_cart, use_container_width=True)

st.markdown("### Engagement Metrics by Churn Status")

engagement_summary = (
    filtered_df.groupby("Churn Status", as_index=False)
    .agg(
        avg_login_frequency=("Login_Frequency", "mean"),
        avg_session_duration=("Session_Duration_Avg", "mean"),
        avg_pages_per_session=("Pages_Per_Session", "mean"),
    )
)

engagement_long = engagement_summary.melt(
    id_vars="Churn Status",
    value_vars=["avg_login_frequency", "avg_session_duration", "avg_pages_per_session"],
    var_name="Metric",
    value_name="Average Value",
)

metric_labels = {
    "avg_login_frequency": "Login Frequency",
    "avg_session_duration": "Session Duration",
    "avg_pages_per_session": "Pages per Session",
}
engagement_long["Metric"] = engagement_long["Metric"].map(metric_labels)
engagement_long["Metric"] = pd.Categorical(
    engagement_long["Metric"],
    categories=["Login Frequency", "Session Duration", "Pages per Session"],
    ordered=True,
)
engagement_long["Churn Status"] = pd.Categorical(
    engagement_long["Churn Status"], categories=CHURN_ORDER, ordered=True
)
engagement_long = engagement_long.sort_values(["Metric", "Churn Status"])

fig_engagement = px.bar(
    engagement_long,
    x="Metric",
    y="Average Value",
    color="Churn Status",
    barmode="group",
    color_discrete_map=CHURN_COLOR_MAP,
    text="Average Value",
    labels={"Average Value": "Average Value", "Metric": "Engagement Metric"},
)
fig_engagement.update_traces(texttemplate="%{text:.1f}", textposition="outside")
fig_engagement = apply_plotly_layout(fig_engagement, height=430)
st.plotly_chart(fig_engagement, use_container_width=True)

st.divider()


# ------------------------------------------------------------
# Customer table and export
# ------------------------------------------------------------
st.markdown("## Filtered Customer Table")
st.caption("Use this table for a more detailed view of the currently selected customer segment.")

columns_to_show = [
    "Churn Status",
    "Risk Segment",
    "Membership_Segment",
    "Country",
    "Login_Frequency",
    "Session_Duration_Avg",
    "Pages_Per_Session",
    "Cart_Abandonment_Rate",
    "Days_Since_Last_Purchase",
    "Total_Purchases",
    "Average_Order_Value",
    "Lifetime_Value",
]

# Sort high-risk and high-abandonment behavior toward the top for stakeholder review.
risk_sort_map = {"High Risk": 0, "Medium Risk": 1, "Low Risk": 2}
table_df = filtered_df[columns_to_show].copy()
table_df["_risk_sort"] = table_df["Risk Segment"].map(risk_sort_map)
table_df = table_df.sort_values(
    by=["_risk_sort", "Cart_Abandonment_Rate", "Days_Since_Last_Purchase"],
    ascending=[True, False, False],
).drop(columns="_risk_sort")

st.dataframe(
    table_df,
    use_container_width=True,
    hide_index=True,
)

csv_data = table_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download filtered customer segment as CSV",
    data=csv_data,
    file_name="filtered_customer_segment.csv",
    mime="text/csv",
)

# ------------------------------------------------------------
# Footer
# ------------------------------------------------------------
st.caption(
    "Built as a complementary Streamlit exploration tool for an E-commerce Customer Churn Analysis project."
)
