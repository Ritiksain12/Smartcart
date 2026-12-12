import pandas as pd
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

SPEND = ["MntWines", "MntFruits", "MntMeatProducts", "MntFishProducts", "MntSweetProducts", "MntGoldProds"]
FEATURES = ["Income", "Total_Spending", "Recency", "NumDealsPurchases", "NumWebPurchases",
            "NumCatalogPurchases", "NumStorePurchases", "NumWebVisitsMonth"]
LABELS = ["Yearly income", "Total spending", "Days since last purchase", "Deal purchases",
          "Web purchases", "Catalogue purchases", "Store purchases", "Web visits per month"]


@st.cache_resource
def train():
    df = pd.read_csv("smartcart_customers.csv")
    df["Income"] = df["Income"].fillna(df["Income"].median())
    df = df[(2026 - df["Year_Birth"] < 90) & (df["Income"] < 600_000)].copy()
    df["Total_Spending"] = df[SPEND].sum(axis=1)
    scaler = StandardScaler().fit(df[FEATURES])
    model = KMeans(n_clusters=3, n_init=10, random_state=42).fit(scaler.transform(df[FEATURES]))
    # Name clusters by average spending, so names never depend on cluster numbers
    order = df.groupby(model.labels_)["Total_Spending"].mean().sort_values().index
    names = dict(zip(order, ["Budget browsers", "Deal-driven shoppers", "Premium buyers"]))
    return df, scaler, model, names


df, scaler, model, names = train()
actions = {"Budget browsers": "Offer low-price bundles and first-purchase offers.",
           "Deal-driven shoppers": "Send timed discounts and loyalty points.",
           "Premium buyers": "Give early access and a premium catalogue."}

st.title("SmartCart customer segments")
values = [st.number_input(label, min_value=0, value=int(df[f].median()))
          for f, label in zip(FEATURES, LABELS)]

if st.button("Find segment"):
    row = pd.DataFrame([values], columns=FEATURES)
    name = names[model.predict(scaler.transform(row))[0]]
    st.subheader(name)
    st.write(actions[name])
