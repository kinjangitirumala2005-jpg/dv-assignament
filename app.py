import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import seaborn as sns

st.set_page_config(page_title="Data Visualizer", layout="wide")

st.title("📊 Interactive Data Visualization App")

# --- File Upload ---
uploaded_file = st.file_uploader("Upload your file (CSV, Excel, or TXT)", type=["csv", "xlsx", "txt"])

if uploaded_file:
    # Detect file type
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    elif uploaded_file.name.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file)
    else:  # TXT
        df = pd.read_csv(uploaded_file, delimiter="\t", engine="python")

    st.subheader("🔍 Data Preview")
    st.dataframe(df.head())

    # --- Choose Visualization ---
    st.sidebar.header("Visualization Options")
    chart_type = st.sidebar.selectbox(
        "Choose visualization",
        ["Word Cloud", "Histogram", "Bar Chart", "Line Chart", "Scatter Plot", "Pie Chart"]
    )

    if chart_type == "Word Cloud":
        text_columns = df.select_dtypes(include=['object']).columns.tolist()
        if text_columns:
            column = st.sidebar.selectbox("Choose text column", text_columns)
            text = " ".join(df[column].astype(str))
            wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)

            fig, ax = plt.subplots(figsize=(10, 5))
            ax.imshow(wordcloud, interpolation="bilinear")
            ax.axis("off")
            st.pyplot(fig)
        else:
            st.warning("No text columns found to generate word cloud.")

    elif chart_type == "Histogram":
        numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
        if numeric_columns:
            column = st.sidebar.selectbox("Choose numeric column", numeric_columns)
            fig, ax = plt.subplots()
            sns.histplot(df[column], kde=True, ax=ax)
            st.pyplot(fig)
        else:
            st.warning("No numeric columns available.")

    elif chart_type == "Bar Chart":
        column = st.sidebar.selectbox("Choose column", df.columns)
        fig, ax = plt.subplots()
        df[column].value_counts().plot(kind="bar", ax=ax)
        st.pyplot(fig)

    elif chart_type == "Line Chart":
        numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
        if numeric_columns:
            column = st.sidebar.selectbox("Choose numeric column", numeric_columns)
            st.line_chart(df[column])
        else:
            st.warning("No numeric columns available.")

    elif chart_type == "Scatter Plot":
        numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
        if len(numeric_columns) >= 2:
            x_axis = st.sidebar.selectbox("X-axis", numeric_columns)
            y_axis = st.sidebar.selectbox("Y-axis", numeric_columns)
            fig, ax = plt.subplots()
            sns.scatterplot(x=df[x_axis], y=df[y_axis], ax=ax)
            st.pyplot(fig)
        else:
            st.warning("Need at least 2 numeric columns.")

    elif chart_type == "Pie Chart":
        column = st.sidebar.selectbox("Choose categorical column", df.columns)
        fig, ax = plt.subplots()
        df[column].value_counts().plot(kind="pie", autopct="%1.1f%%", ax=ax)
        ax.set_ylabel("")  # remove y-label
        st.pyplot(fig)

else:
    st.info("👆 Upload a file to begin.")
