import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="SOC Threat Intelligence Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SOC Threat Intelligence Dashboard")
st.caption("Cybersecurity | Threat Investigation | SOC Analyst Portfolio")


@st.cache_data
def load_data():
    return pd.read_csv("threat_data.csv")


df = load_data()

st.sidebar.header("Investigation Filters")

threat_filter = st.sidebar.multiselect(
    "Threat Level",
    df["threat_level"].unique(),
    default=df["threat_level"].unique()
)

type_filter = st.sidebar.multiselect(
    "Indicator Type",
    df["type"].unique(),
    default=df["type"].unique()
)

filtered_df = df[
    df["threat_level"].isin(threat_filter) &
    df["type"].isin(type_filter)
]

st.subheader("Security Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Indicators", len(filtered_df))
col2.metric("High Risk", len(
    filtered_df[filtered_df["threat_level"] == "HIGH"]))
col3.metric("Medium Risk", len(
    filtered_df[filtered_df["threat_level"] == "MEDIUM"]))
col4.metric("Low Risk", len(filtered_df[filtered_df["threat_level"] == "LOW"]))

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Threat Distribution")

    counts = (
        filtered_df["threat_level"]
        .value_counts()
        .reindex(["HIGH", "MEDIUM", "LOW"], fill_value=0)
        .rename_axis("Threat Level")
        .reset_index(name="Count")
    )

    fig = px.bar(
        counts,
        x="Threat Level",
        y="Count",
        color="Threat Level",
        title="Indicators by Risk Level"
    )

    st.plotly_chart(fig, width="stretch")

with right:
    st.subheader("Indicator Types")

    type_counts = (
        filtered_df["type"]
        .value_counts()
        .rename_axis("Type")
        .reset_index(name="Count")
    )

    fig2 = px.pie(
        type_counts,
        names="Type",
        values="Count",
        title="IP vs Domain Indicators"
    )

    st.plotly_chart(fig2, width="stretch")

st.divider()

st.subheader("🔎 Indicator Investigation")

if not filtered_df.empty:
    selected_indicator = st.selectbox(
        "Select an indicator",
        filtered_df["indicator"].tolist()
    )

    details = filtered_df[
        filtered_df["indicator"] == selected_indicator
    ].iloc[0]

    st.write("**Indicator:**", details["indicator"])
    st.write("**Type:**", details["type"])
    st.write("**Threat Level:**", details["threat_level"])
    st.write("**Category:**", details["category"])
    st.write("**Description:**", details["description"])
else:
    st.info("No indicators match the selected filters.")

st.divider()

st.subheader("📋 Investigation Records")

st.dataframe(filtered_df, width="stretch", hide_index=True)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Investigation Report (CSV)",
    data=csv,
    file_name="threat_investigation_report.csv",
    mime="text/csv"
)

st.caption(
    "Training simulation only. All indicators are fictional. "
    "Threat classifications are illustrative and are not verified intelligence."
)
