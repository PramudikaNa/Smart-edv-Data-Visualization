import streamlit as st
from modules.data_loader import load_data
from modules.data_understanding import detect_column_types
from modules.visualization import plot_histogram
from modules.insight_generator import generate_numeric_insight
from modules.insight_generator import generate_numeric_insight, generate_categorical_insight, generate_summary

st.title("Smart Exploratory Data Visualization")

file = st.file_uploader("Upload Dataset")

if file:
    df = load_data(file)

    st.subheader("Preview Data")
    st.write(generate_summary(df))
    st.write(df.head())
    

    types = detect_column_types(df)

    col = st.selectbox("Pilih Kolom", df.columns)

    if col in types["numeric"]:
        fig = plot_histogram(df, col)
        st.pyplot(fig)

        insight = generate_numeric_insight(df, col)
        st.info(insight)
        
    elif col in types["categorical"]:
        st.bar_chart(df[col].value_counts())

        insight = generate_categorical_insight(df, col)
        st.info(insight)