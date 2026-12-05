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

st.header("📋Some Insights And The Conclusion")
st.write("This section provides an overview of students' academic performance and lifestyle habits.\n It highlights key findings related to study hours, GPA, sleep duration, attendance, and physical activity.\n To better understand the factors that may influence students' academic success.\nExplore the data to discover patterns, identify trends, and understand the relationship between students' daily habits and their academic performance.")


Male = df[df["gender"] == "Male"]
Female = df[df["gender"] == "Female"]

selected_gender = st.selectbox("Select Gender", ["All", "Male", "Female"], key="gender_filter")

if selected_gender == "Male":
    df_filtered = Male
elif selected_gender == "Female":
    df_filtered = Female
else:
    df_filtered = df

col3 ,col4 = st.columns(2)
with col3:
        st.metric(label = " The Average Study Hours" , value=df_filtered["study_hours_per_day"].mean().round(2))

with col4:
        st.metric(label= "The Average Sleep Hours", value=df_filtered["sleep_hours"].mean().round(2))

st.divider()
#-----------------------------------------------

col5 ,col6 = st.columns(2)
with col5:
        st.metric(label = " The Average GPA" , value=df_filtered["GPA"].mean().round(2))

with col6:
        st.metric(label= "The Average Screen Time Hours", value=df_filtered["screen_time_hours"].mean().round(2))

st.divider()
#----------------------------------------------