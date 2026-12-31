"""Interactive Streamlit dashboard for the country data project."""
from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data/processed/countries_features.csv"
MODEL_PATH = ROOT / "models/population_model.joblib"
METRICS_PATH = ROOT / "reports/model_metrics.json"

st.set_page_config(page_title="Country Data Explorer", page_icon="🌍", layout="wide")
st.title("🌍 Country Data Explorer")
st.caption("Milestone 1 country data pipeline extended with feature engineering and a baseline machine-learning model.")

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

df = load_data()

with st.sidebar:
    st.header("Explore countries")
    regions = sorted(df["region"].dropna().unique().tolist())
    selected_regions = st.multiselect("Region", regions, default=regions)
    min_pop, max_pop = int(df.population.min()), int(df.population.max())
    pop_range = st.slider("Population range", min_value=min_pop, max_value=max_pop, value=(min_pop, max_pop), format="%d")
    landlocked_filter = st.selectbox("Landlocked status", ["All", "Landlocked", "Coastal"])

filtered = df[df.region.isin(selected_regions) & df.population.between(*pop_range)].copy()
if landlocked_filter == "Landlocked":
    filtered = filtered[filtered.landlocked == True]
elif landlocked_filter == "Coastal":
    filtered = filtered[filtered.landlocked == False]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Countries / territories", f"{len(filtered):,}")
c2.metric("Total population", f"{filtered.population.sum():,.0f}")
c3.metric("Median population density", f"{filtered.population_density.median():,.2f} / km²")
c4.metric("Regions represented", f"{filtered.region.nunique()}")

st.subheader("Country map")
map_df = filtered.dropna(subset=["country_code"])
map_df = map_df[map_df.country_code.astype(str).str.len() == 3]
if not map_df.empty:
    fig_map = px.choropleth(map_df, locations="country_code", locationmode="ISO-3", color="population_density",
        hover_name="country_name", hover_data={"population": ":,", "area": ":,", "population_density": ":.2f", "country_code": True},
        color_continuous_scale="Viridis", title="Population density by country (people per km²)")
    st.plotly_chart(fig_map, use_container_width=True)
else:
    st.info("No mappable countries match the current filters.")

st.subheader("Interactive analysis")
tab1, tab2, tab3 = st.tabs(["Population", "Area & density", "Languages & borders"])
with tab1:
    top = filtered.nlargest(20, "population").sort_values("population")
    fig = px.bar(top, x="population", y="country_name", orientation="h", color="region", title="20 most populous filtered countries", labels={"population":"Population", "country_name":"Country"})
    st.plotly_chart(fig, use_container_width=True)
with tab2:
    fig = px.scatter(filtered, x="area", y="population", color="region", size="num_bordering_countries", hover_name="country_name", log_x=True, log_y=True, title="Population versus area (log scales)")
    st.plotly_chart(fig, use_container_width=True)
    dens = filtered.dropna(subset=["population_density"])
    fig2 = px.histogram(dens, x="population_density", color="region", nbins=35, title="Population density distribution", labels={"population_density":"People per km²"})
    st.plotly_chart(fig2, use_container_width=True)
with tab3:
    lang = filtered.groupby("region", as_index=False).num_official_languages.mean().sort_values("num_official_languages", ascending=False)
    fig = px.bar(lang, x="region", y="num_official_languages", title="Average number of listed official languages by region", labels={"num_official_languages":"Average language count"})
    st.plotly_chart(fig, use_container_width=True)
    fig2 = px.scatter(filtered, x="num_bordering_countries", y="num_official_languages", color="region", hover_name="country_name", title="Language count versus bordering-country count")
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Country table")
show_cols = ["country_name", "capital", "region", "subregion", "population", "area", "population_density", "num_official_languages", "num_bordering_countries", "landlocked"]
st.dataframe(filtered[show_cols].sort_values("population", ascending=False), use_container_width=True, hide_index=True)

st.subheader("Machine-learning output: population estimate")
st.write("The model estimates population from area, region/subregion, landlocked status, and engineered language, border, currency, capital, and area features. Population-derived features are deliberately excluded to prevent target leakage.")
try:
    bundle = load_model()
    with open(METRICS_PATH, encoding="utf-8") as f:
        metrics = json.load(f)
    chosen = st.selectbox("Choose a country to inspect", df.country_name.sort_values().tolist())
    row = df.loc[df.country_name == chosen].iloc[[0]]
    pred_log = bundle["pipeline"].predict(row[bundle["features"]])[0]
    prediction = max(0, int(round(np.expm1(pred_log))))
    actual = int(row.population.iloc[0])
    a, b = st.columns(2)
    a.metric("Model estimated population", f"{prediction:,}")
    b.metric("Recorded population", f"{actual:,}")
    st.caption("This is an estimate, not an official statistic. It may be inaccurate for individual countries.")
    st.markdown("**Held-out test-set performance**")
    m1, m2, m3 = st.columns(3)
    m1.metric("Random Forest MAE (log)", f"{metrics['random_forest']['mae_log_population']:.3f}")
    m2.metric("Random Forest RMSE (log)", f"{metrics['random_forest']['rmse_log_population']:.3f}")
    m3.metric("Random Forest R² (log)", f"{metrics['random_forest']['r2_log_population']:.3f}")
    compare = pd.DataFrame({"Model":["Median baseline", "Random Forest"], "MAE (log population)":[metrics["baseline_dummy_median"]["mae_log_population"], metrics["random_forest"]["mae_log_population"]]})
    st.plotly_chart(px.bar(compare, x="Model", y="MAE (log population)", title="Baseline versus Random Forest (lower is better)"), use_container_width=True)
except FileNotFoundError:
    st.warning("Model files not found. Run `python src/features.py` then `python src/train_model.py` from the project root.")

st.divider()
st.subheader("Data ethics and limitations")
st.write("Country-level datasets can become stale because population and administrative information change at different rates. The source may also classify dependent territories and disputed territories differently from other providers. Regional labels can carry political assumptions, while listed languages and borders may be incomplete. This dashboard therefore presents the source fields as reported rather than as definitive political judgments, keeps the country/territory distinction visible in the underlying records, and treats model predictions as estimates rather than facts. Users should check source dates and authoritative sources before making consequential decisions.")
