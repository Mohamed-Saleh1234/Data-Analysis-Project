import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Student Analysis Dashboard",
    page_icon="🎓",
    layout="wide"
)


# Custom CSS

with open("style.css", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# Load Data
df = pd.read_csv("Cleaned.csv")

# Title
st.title("🎓 Student Lifestyle & Academic Performance")

st.write(
    "Explore students' academic performance, "
    "lifestyle habits, and AI tool usage."
)
#------------------------------------------
st.divider()
col1,col2 = st.columns(2)
with col1:
        st.metric(label= "The Total Number Of Students" , value = "10,000")
with col2:
        st.metric(label= "The Total Columns" , value=(26))
st.divider()
#------------------------------------------

st.subheader("Dataset Preview")

st.dataframe(df)
#-------------------------------------------
st.divider()


st.divider()
#----------------------------------------------

st.write(""" 🎓 Student Lifestyle & Academic Performance Dataset

\n 1. 📊 The dataset contains **27 columns** describing students' lifestyles and academic performance.
\n 2. 👥 It includes personal information such as age, gender, country, and university major.
\n 3. 📚 It provides academic information, including GPA, study hours, attendance, and exam scores.
\n 4. 😴 It covers lifestyle habits such as sleep, screen time, gaming, and exercise.
\n 5. 📱 It explores students' social media usage and daily technology habits.
\n 6. 🤖 It examines AI tool usage and students' favorite AI tools.
\n 7. 🧠 It includes mental stress levels and other personal factors.
\n 8. ☕ It provides information about coffee consumption and extracurricular activities.
\n 9. 💼 It includes social and economic factors such as part-time jobs and family income.
\n 10. 🔍 The main goal is to analyze relationships between students' lifestyles, habits, AI usage, and academic performance.""")
st.divider()
