import streamlit as st
import pandas as pd
import plotly.express as px

# Load Custom CSS
with open("style.css", encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

    df = pd.read_csv("Cleaned.csv")

col7 , col8 = st.columns(2 ,border=True)

with col7:
    st.title("🤖Favourite Ai Tool Counts")
    favorite_Ai_tool_counts = df["favorite_AI_tool"].value_counts().reset_index()
    fig1 = px.bar(favorite_Ai_tool_counts, x="favorite_AI_tool" ,y="count", title="🤖 Favorite AI Tool Counts", labels={"favorite_AI_tool": "Favorite AI Tool", "count": "Count"}, template="plotly_dark")
    st.plotly_chart(fig1)


with col8:
    st.title("🎓Major Counts")
    major_counts = df["major"].value_counts().reset_index()
    fig2 = px.histogram(major_counts, x="major", y="count", title="🎓 Major Distribution", template="plotly_dark", labels = {"major" : "🎓 Major" , "count" : "Count"})
    st.plotly_chart(fig2)

st.divider()
#------------------------------------------------


col9 , col10 = st.columns(2 ,border=True)

with col9:
    st.title("📊Are All Students In Relationship")
    relation = df["relationship_status"].value_counts().reset_index()
    fig3 = px.pie(relation, names="relationship_status", values="count", title="📊 Relationship Status Distribution", template="plotly_dark")
    st.plotly_chart(fig3)

with col10:
    st.title("💼How many students have a part-time job?")
    fig4 = px.pie(df['part_time_job'].value_counts().reset_index(), names="part_time_job", values="count", title="💼 Part-Time Job Distribution", template="plotly_dark")
    st.plotly_chart(fig4)
st.divider()

col11,col12 = st.columns(2 , border=True)
with col11:
    st.title("🌐Internet Quality Distribution")
    fig5 = px.pie(df["internet_quality"].value_counts().reset_index(), names="internet_quality", values="count", title="🌐Internet Quality Distribution", labels={"internet_quality": "Internet Quality", "count": "Count"}, template="plotly_dark",hole=0.25)
    st.plotly_chart(fig5)


with col12:
    st.title("family_income_level")
    fig6 = px.bar(df["family_income_level"].value_counts().reset_index(), x = "family_income_level", y = "count", title="💵 Family Income Level Distribution", labels={"family_income_level": "Family Income Level", "count": "Count"}, template="plotly_dark")
    st.plotly_chart(fig6)