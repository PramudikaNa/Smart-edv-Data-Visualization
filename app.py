import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

from modules.data_loader import load_data
from modules.data_understanding import detect_column_types
from modules.visualization import auto_plot, plot_correlation_heatmap
from modules.report_generator import generate_pdf_report
from modules.insight_generator import (
    generate_numeric_insight,
    generate_categorical_insight,
    generate_summary,
    generate_correlation_insight
)

def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
        
load_css()

st.title("Smart Exploratory Data Visualization")

file = st.file_uploader("Upload Dataset")

if file:
    df = load_data(file)

    st.subheader("Preview Data")
    st.success(generate_summary(df))
    st.write(df.head())

    types = detect_column_types(df)

    # filter sidebar
    st.sidebar.subheader("Filter Data")

    filtered_df = df.copy()

    for col_cat in types["categorical"]:
        unique_vals = df[col_cat].dropna().unique()

        selected_vals = st.sidebar.multiselect(
            f"Filter {col_cat}",
            options=unique_vals,
            default=unique_vals
        )

        filtered_df = filtered_df[filtered_df[col_cat].isin(selected_vals)]

    # pilih kolom dn grafik
    col = st.selectbox("Pilih Kolom", filtered_df.columns)

    chart_type = st.selectbox(
        "Pilih Jenis Grafik",
        ["Auto", "Histogram", "Bar Chart", "Boxplot"]
    )

    # visualisasi
    fig, ax = plt.subplots()

    if chart_type == "Histogram":
        sns.histplot(filtered_df[col], ax=ax)

    elif chart_type == "Bar Chart":
        filtered_df[col].value_counts().plot(kind='bar', ax=ax)

    elif chart_type == "Boxplot":
        sns.boxplot(x=filtered_df[col], ax=ax)

    else:
        fig = auto_plot(filtered_df, col, types)

    st.pyplot(fig)

    # insight otmatis
    if col in types["numeric"]:
        insight = generate_numeric_insight(filtered_df, col)
    elif col in types["categorical"]:
        insight = generate_categorical_insight(filtered_df, col)
    else:
        insight = "Tipe data tidak dikenali"

    st.info(insight)

    # heatmap korelasiI
    st.subheader("Heatmap Korelasi")

    fig_corr, corr = plot_correlation_heatmap(filtered_df)
    st.pyplot(fig_corr)

    # insigh korelais
    insights_corr = generate_correlation_insight(corr)

    for ins in insights_corr:
        st.warning(ins)
        
    # pdf generator report
    if st.button("Generate PDF Report"):
        filename = "report.pdf"

        summary = generate_summary(filtered_df)

        if col in types["numeric"]:
            main_insight = generate_numeric_insight(filtered_df, col)
        else:
            main_insight = generate_categorical_insight(filtered_df, col)

        generate_pdf_report(
            filename,
            summary,
            main_insight,
            insights_corr
        )

        with open(filename, "rb") as f:
            st.download_button(
                label="Download Report",
                data=f,
                file_name="Smart_EDV_Report.pdf",
                mime="application/pdf"
            )
            
st.markdown("---")
st.markdown("Developed by Mahasiswa Teknik Informatika 🚀")