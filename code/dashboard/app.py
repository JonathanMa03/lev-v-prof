"""Explore training data and display R model results."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
TABLES = ROOT / "results/tables"
LABELS = {
    "log_output": "Log output (millions of 2021 USD, current PPPs)",
    "log_capital": "Log capital stock (millions of 2021 USD, current PPPs)",
    "log_labor": "Log employment (millions of persons engaged)",
}


def table(name):
    return pd.read_csv(TABLES / f"{name}.csv")


st.set_page_config(page_title="Production functions | PWT 11.0", layout="wide")
st.title("How well do capital and labor predict output?")
st.caption("2023 country cross-section · Penn World Table 11.0 · Feenstra, Inklaar & Timmer (2015)")

try:
    data = pd.read_csv(ROOT / "data/processed/pwt_cross_section.csv")
    partitions = table("partitions")
    training = data.merge(partitions.query("split == 'train'"), on="countrycode", validate="one_to_one")
    metrics = table("test_metrics")
except FileNotFoundError:
    st.info("Run the Python preparation and R analysis commands in the README to populate this dashboard.")
    st.stop()

explore, baseline, compare = st.tabs(["Training data", "Baseline diagnostics", "Model comparison"])

with explore:
    st.write(f"{len(training)} training countries from {len(data)} eligible observations.")
    variable = st.selectbox("Input", ["log_capital", "log_labor"], format_func=LABELS.get)
    chart, distribution = st.columns([2, 1])
    chart.plotly_chart(px.scatter(
        training, x=variable, y="log_output", hover_name="country", labels=LABELS,
    ))
    distribution.plotly_chart(px.histogram(training, x=variable, labels=LABELS))
    st.dataframe(training[list(LABELS)].describe().rename(columns=LABELS).round(2))
    audit = pd.read_csv(ROOT / "data/metadata/eligibility.csv")
    with st.expander("Countries excluded because a required measure was unavailable or invalid"):
        st.dataframe(audit.loc[~audit["eligible"], ["country", "cgdpo", "cn", "emp"]],
                     hide_index=True)

with baseline:
    st.dataframe(table("coefficients").round(3), hide_index=True)
    st.caption("95% intervals use HC3 standard errors and a normal approximation.")
    diagnostics = table("baseline_diagnostics")
    st.plotly_chart(px.scatter(
        diagnostics, x="fitted", y="residual", hover_name="country",
        labels={"fitted": "Fitted log output", "residual": "Observed minus fitted log output"},
    ).add_hline(y=0, line_dash="dash"))
    st.dataframe(table("baseline_summary").round(4), hide_index=True)
    with st.expander("Most influential training observations by Cook’s distance"):
        st.dataframe(diagnostics.nlargest(10, "cooks_distance").round(3), hide_index=True)

with compare:
    st.dataframe(metrics.round(4), hide_index=True)
    st.caption("All errors are on the natural-log scale. Test R² uses the training-mean prediction as its reference.")
    st.dataframe(table("selected").round(5), hide_index=True)
    st.caption("Tuned values are the ridge penalty, GAM basis size per smooth, and tree depth cap.")
    model = st.selectbox("Model", metrics["model"])
    held_out = table("test_predictions").loc[lambda rows: rows["model"].eq(model)]
    lower = held_out[["observed", "predicted"]].min().min()
    upper = held_out[["observed", "predicted"]].max().max()
    st.plotly_chart(px.scatter(
        held_out, x="observed", y="predicted", hover_name="country",
        labels={"observed": "Observed log output", "predicted": "Predicted log output"},
    ).add_shape(type="line", x0=lower, y0=lower, x1=upper, y1=upper, line_dash="dash"))
    with st.expander("Training-based tuning results"):
        st.dataframe(table("tuning").round(5), hide_index=True)
        st.dataframe(table("gam_complexity").round(4), hide_index=True)
        st.dataframe(table("tree_complexity"), hide_index=True)
    with st.expander("Local slopes at observed training input pairs"):
        slope_variable = st.selectbox("Input for slope", list(LABELS)[1:], format_func=LABELS.get)
        slopes = table("local_slopes").loc[lambda rows: rows["input"].eq(slope_variable)]
        st.plotly_chart(px.scatter(
            slopes, x="log_input", y=["ols", "ridge", "gam"], hover_name="country",
            labels={"log_input": LABELS[slope_variable], "value": "Local slope", "variable": "Model"},
        ))
        st.caption("Slopes describe fitted conditional associations. Inputs are correlated, particularly relevant at sparse input combinations.")

st.markdown("[Penn World Table 11.0 source and documentation](https://doi.org/10.34894/FABVLR)")
