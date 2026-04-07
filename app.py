import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dynamic Chart Board", layout="wide")

# Title
st.title("📊 Dynamic Chart Board")
st.caption("Student Academic Performance Analyzer")

# ✅ Updated Data (Your Names)
data = {
    "Name": ["Sammena", "Nikitha", "Gopi Chand"],
    "Maths": [88, 76, 65],
    "Physics": [84, 72, 60],
    "Chemistry": [82, 70, 58],
    "Group": ["A", "B", "C"]
}

df = pd.DataFrame(data)

# Filter
group = st.selectbox("Select Group", ["All", "A", "B", "C"])

if group != "All":
    df = df[df["Group"] == group]

# Calculations
df["Average"] = df[["Maths", "Physics", "Chemistry"]].mean(axis=1)

total_students = len(df)
class_avg = df["Average"].mean()
pass_rate = (df["Average"] >= 50).mean() * 100
topper = df.loc[df["Average"].idxmax(), "Name"]

# Dashboard Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("👥 Total Students", total_students)
col2.metric("📈 Class Average", f"{class_avg:.2f}%")
col3.metric("✅ Pass Rate", f"{pass_rate:.0f}%")
col4.metric("🏆 Top Scorer", topper)

st.divider()

# Charts Section
col5, col6 = st.columns(2)

with col5:
    st.subheader("📊 Average Score by Subject")
    subject_avg = df[["Maths", "Physics", "Chemistry"]].mean()
    st.bar_chart(subject_avg)

with col6:
    st.subheader("🎯 Grade Distribution")

    def grade(avg):
        if avg >= 85:
            return "A+"
        elif avg >= 70:
            return "A"
        elif avg >= 50:
            return "B"
        else:
            return "C"

    df["Grade"] = df["Average"].apply(grade)
    grade_count = df["Grade"].value_counts()

    st.bar_chart(grade_count)

st.divider()

# Student Table
st.subheader("📋 Student Data")
st.dataframe(df)