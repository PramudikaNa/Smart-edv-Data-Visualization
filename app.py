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

# config
st.set_page_config(layout="wide")

# load css
def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# judul dashboard
st.title("Smart Exploratory Data Visualization")

file = st.file_uploader("Upload Dataset")

if file:
    df = load_data(file)

    st.subheader("Preview Data Awal")
    st.success(generate_summary(df))
    st.dataframe(df.head(), use_container_width=True)

    types = detect_column_types(df)


    # sidebar filter data kategorikal

    st.sidebar.title("⚙️ Control Panel")

    filtered_df = df.copy()

    # filter data kategorikal
    st.sidebar.subheader("Filter Kategori")

    if len(types["categorical"]) == 0:  
        st.sidebar.info("Tidak ada kolom kategorikal")

    for col_cat in types["categorical"]:
        unique_vals = df[col_cat].dropna().unique()

        selected_vals = st.sidebar.multiselect(
            f"{col_cat}",
            options=unique_vals,
            default=unique_vals
        )

        filtered_df = filtered_df[filtered_df[col_cat].isin(selected_vals)]

    # filter data numerik
    st.sidebar.subheader("Filter Numerik")

    for col_num in types["numeric"]:
        min_val = float(df[col_num].min())
        max_val = float(df[col_num].max())

        selected_range = st.sidebar.slider(
            f"{col_num}",
            min_val,
            max_val,
            (min_val, max_val)
        )

        filtered_df = filtered_df[
            filtered_df[col_num].between(selected_range[0], selected_range[1])
        ]

    # pilih grafik visualisasi

    col = st.selectbox("Pilih Kolom", filtered_df.columns)

    chart_type = st.selectbox(
        "Pilih Jenis Grafik",
        [
            "Auto",
            "Histogram",
            "Bar Chart",
            "Boxplot",
            "Line Chart",
            "Scatter Plot",
            "Pie Chart",
            "Violin Plot",
            "Count Plot"
        ]
    )

    # khusus grafik scatter plot (y axis)

    col2_scatter = None
    if chart_type == "Scatter Plot":
        col2_scatter = st.selectbox("Pilih Kolom Y", filtered_df.columns)


    # preview data sesuai grafik (bentuk tabel)

    st.subheader("Preview Data (Sesuai Grafik)")

    if chart_type == "Scatter Plot":
        preview_df = filtered_df[[col, col2_scatter]]
    else:
        preview_df = filtered_df[[col]]

    st.write(f"Jumlah data: {preview_df.shape[0]} baris")
    st.dataframe(preview_df, use_container_width=True, height=250)


    # visualisai dan insight

    col1, col2 = st.columns([2, 1])

    with col1:
        fig, ax = plt.subplots()

        if chart_type == "Histogram":
            sns.histplot(filtered_df[col], ax=ax)

        elif chart_type == "Bar Chart":
            filtered_df[col].value_counts().plot(kind='bar', ax=ax)

        elif chart_type == "Boxplot":
            sns.boxplot(x=filtered_df[col], ax=ax)

        elif chart_type == "Line Chart":
            filtered_df[col].plot(kind='line', ax=ax)

        elif chart_type == "Scatter Plot":
            sns.scatterplot(
                x=filtered_df[col],
                y=filtered_df[col2_scatter],
                ax=ax
            )

        elif chart_type == "Pie Chart":
            data = filtered_df[col].value_counts()
            ax.pie(data, labels=data.index, autopct='%1.1f%%')

        elif chart_type == "Violin Plot":
            sns.violinplot(x=filtered_df[col], ax=ax)

        elif chart_type == "Count Plot":
            sns.countplot(x=filtered_df[col], ax=ax)

        else:
            fig = auto_plot(filtered_df, col, types)

        st.pyplot(fig, use_container_width=True)

    with col2:
        st.subheader("Insight")

        if col in types["numeric"]:
            insight = generate_numeric_insight(filtered_df, col)
        elif col in types["categorical"]:
            insight = generate_categorical_insight(filtered_df, col)
        else:
            insight = "Tipe data tidak dikenali"

        st.info(insight)


    # heatmap dan insight

    st.subheader("Heatmap & Insight Korelasi")

    hcol1, hcol2 = st.columns([2, 1])

    with hcol1:
        fig_corr, corr = plot_correlation_heatmap(filtered_df)
        st.pyplot(fig_corr, use_container_width=True)

    with hcol2:
        st.subheader("Insight Korelasi")

        insights_corr = generate_correlation_insight(corr)

        for ins in insights_corr:
            st.success(ins)

        # fokus ke stroke
        if "stroke" in corr.columns:
            st.subheader("Korelasi dengan Stroke")
            stroke_corr = corr["stroke"].sort_values(ascending=False)

            for var, val in stroke_corr.items():
                if var != "stroke":
                    st.write(f"{var}: {val:.2f}")

    # analisis dengan stroke

    if "stroke" in filtered_df.columns and col != "stroke":
        st.subheader("Perbandingan dengan Stroke")

        fig2, ax2 = plt.subplots(figsize=(6, 3))
        sns.boxplot(x=filtered_df["stroke"], y=filtered_df[col], ax=ax2)
        st.pyplot(fig2, use_container_width=True)

    # PDF report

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

# footer
st.markdown("---")
st.markdown("Developed by Kelompok 5 Visualisasi Data")