import streamlit as st
import pandas as pd
import plotly.express as px

# Page ki setting
st.set_page_config(page_title="NITI Aayog SDG Dashboard", layout="wide")

# Title aur Introduction
st.title("📊 NITI Aayog: India State SDG Progress Tracker")
st.markdown("Yeh dashboard **Sustainable Development Goals (SDG)** ke basis par Indian states ki performance dikhata hai.")

# NITI Aayog SDG Dataset (Row-wise format - 100% Error Free)
rows = [
    ("Kerala", 75, 72, 80, 78, "Front Runner"),
    ("Tamil Nadu", 74, 81, 69, 90, "Front Runner"),
    ("Himachal Pradesh", 74, 78, 74, 100, "Front Runner"),
    ("Goa", 72, 72, 71, 100, "Front Runner"),
    ("Uttarakhand", 72, 77, 70, 79, "Front Runner"),
    ("Karnataka", 72, 78, 64, 87, "Front Runner"),
    ("Maharashtra", 70, 83, 64, 65, "Front Runner"),
    ("Gujarat", 69, 86, 52, 72, "Front Runner"),
    ("Uttar Pradesh", 60, 60, 51, 53, "Performer"),
    ("Bihar", 52, 66, 29, 78, "Performer")
]

columns = [
    "State",
    "Overall_SDG_Score",
    "Good_Health_Score",
    "Quality_Education_Score",
    "Clean_Energy_Score",
    "Category"
]
df = pd.DataFrame(rows, columns=columns)

# Sidebar Filter
st.sidebar.header("Filter Options")
selected_category = st.sidebar.multiselect(
    "Category Chunein:",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[df["Category"].isin(selected_category)]

# Top Metrics (Key Numbers)
col1, col2, col3 = st.columns(3)
col1.metric("Average SDG Score", f"{filtered_df['Overall_SDG_Score'].mean():.1f} / 100")
col2.metric("Top Performing State", filtered_df.loc[filtered_df['Overall_SDG_Score'].idxmax(), 'State'])
col3.metric("Total States Analyzed", len(filtered_df))

st.divider()

# Chart 1: Overall SDG Score Bar Chart
st.subheader("1. State-wise Overall SDG Score")
fig1 = px.bar(
    filtered_df, 
    x="State", 
    y="Overall_SDG_Score", 
    color="Category",
    text="Overall_SDG_Score",
    color_discrete_map={"Front Runner": "#2E8B57", "Performer": "#FFA500"}
)
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Health vs Education Comparison
st.subheader("2. Health vs. Education Performance")
fig2 = px.scatter(
    filtered_df,
    x="Good_Health_Score",
    y="Quality_Education_Score",
    size="Overall_SDG_Score",
    color="State",
    hover_name="State",
    labels={"Good_Health_Score": "Health Score", "Quality_Education_Score": "Education Score"}
)
st.plotly_chart(fig2, use_container_width=True)

# Policy Recommendations
st.subheader("💡 Key Policy Insights")
st.info("""
* **Education Focus:** Bihar (29) aur Uttar Pradesh (51) mein Quality Education par targeted schemes ki zaroorat hai.
* **Best Practices:** Kerala aur Tamil Nadu ke healthcare aur education models ko Aspirational Districts mein implement kiya ja sakta hai.
""")

# Raw Data Table
with st.expander("Poora Data Table Dekhein"):
    st.dataframe(filtered_df)
