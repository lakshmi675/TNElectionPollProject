
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Tamil Nadu Election Dashboard 2026",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(
    '''
    <style>
    .main {
        background: linear-gradient(to right,#0f172a,#1e293b);
        color:white;
    }
    h1,h2,h3 {
        color:#f8fafc;
    }
    .stButton>button {
        background-color:#2563eb;
        color:white;
        border-radius:12px;
        height:50px;
        width:220px;
        font-size:18px;
        border:none;
    }
    .metric-card {
        background:#1e293b;
        padding:20px;
        border-radius:15px;
        text-align:center;
        box-shadow:0px 0px 10px rgba(255,255,255,0.1);
    }
    </style>
    ''',
    unsafe_allow_html=True
)

st.title("🗳 Tamil Nadu 2026 Election Polling Dashboard")

df = pd.read_csv("tn_2026_election_data.csv")

# Sidebar
st.sidebar.title("Filter Options")

party = st.sidebar.multiselect(
    "Select Parties",
    df["Party"].unique(),
    default=df["Party"].unique()
)

filtered_df = df[df["Party"].isin(party)]

# Metrics
col1,col2,col3 = st.columns(3)

with col1:
    st.metric("Total Constituencies", filtered_df["Constituency"].nunique())

with col2:
    st.metric("Average Voting %", round(filtered_df["Voting_Percentage"].mean(),2))

with col3:
    st.metric("Average Non Voting %", round(filtered_df["Non_Voting_Percentage"].mean(),2))

st.divider()

# Dataset
with st.expander("📄 View Full Election Dataset"):
    st.dataframe(filtered_df, use_container_width=True)

# Vote chart
st.subheader("📊 Constituency-wise Voting Percentage")

fig1 = px.bar(
    filtered_df,
    x="Constituency",
    y="Voting_Percentage",
    color="Party",
    barmode="group",
    template="plotly_dark"
)

st.plotly_chart(fig1, use_container_width=True)

# Non voting chart
st.subheader("🚫 Non Voting Percentage")

fig2 = px.line(
    filtered_df,
    x="Constituency",
    y="Non_Voting_Percentage",
    color="Party",
    markers=True,
    template="plotly_dark"
)

st.plotly_chart(fig2, use_container_width=True)

# Alliance chart
st.subheader("🤝 Alliance Performance")

fig3 = px.sunburst(
    filtered_df,
    path=["Alliance","Party"],
    values="Seats_Predicted",
    color="Voting_Percentage",
    template="plotly_dark"
)

st.plotly_chart(fig3, use_container_width=True)

# Popup simulation
if st.button("Show Winning Prediction"):
    top = filtered_df.groupby("Party")["Seats_Predicted"].sum().idxmax()
    seats = filtered_df.groupby("Party")["Seats_Predicted"].sum().max()
    st.success(f"🏆 Predicted Leading Party: {top} with {seats} seats")

if st.button("Show Alliance Insights"):
    st.info("TVK Alliance gaining youth support. DMK retaining urban vote bank. AIADMK strong in western districts.")

# Pie chart
st.subheader("🧩 Overall Vote Share")

fig4 = px.pie(
    filtered_df,
    names="Party",
    values="Voting_Percentage",
    hole=0.5,
    template="plotly_dark"
)

st.plotly_chart(fig4, use_container_width=True)

st.success("Tamil Nadu Election Dashboard Loaded Successfully")
