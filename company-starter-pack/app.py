import streamlit as st
import pandas as pd

st.set_page_config(page_title="Company Starter Pack", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("people.csv")
    df.fillna("", inplace=True)
    df["search"] = (
        df["name"] + " " +
        df["role"] + " " +
        df["team"] + " " +
        df["notes"]
    ).str.lower()
    return df

df = load_data()

st.title("👋 Company Starter Pack")
st.caption("Quick lookup before meetings — names, roles, influence.")

query = st.text_input("Search name / role / team")

col1, col2, col3 = st.columns(3)
with col1:
    location = st.selectbox("Location", ["All"] + sorted(df.location.unique()))
with col2:
    team = st.selectbox("Team", ["All"] + sorted(df.team.unique()))
with col3:
    importance = st.selectbox("Importance", ["All", "★★", "★", "Team"])

filtered = df.copy()

if query:
    filtered = filtered[filtered.search.str.contains(query.lower())]

if location != "All":
    filtered = filtered[filtered.location == location]

if team != "All":
    filtered = filtered[filtered.team == team]

if importance != "All":
    imp_map = {"★★": 2, "★": 1, "Team": 0}
    filtered = filtered[filtered.importance == imp_map[importance]]

filtered = filtered.sort_values(by=["importance", "name"], ascending=[False, True])

st.subheader(f"Results ({len(filtered)})")

for _, r in filtered.iterrows():
    with st.container(border=True):
        st.markdown(f"### {r.name}")
        st.write(f"**Role:** {r.role}")
        st.write(f"**Team:** {r.team}")
        st.write(f"**Location:** {r.location}")
        st.write(f"**Importance:** {'★★' if r.importance==2 else '★' if r.importance==1 else 'Team'}")
        if r.notes:
            st.info(r.notes)
