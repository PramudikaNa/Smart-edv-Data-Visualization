def generate_summary(df):
    return f"Dataset memiliki {df.shape[0]} baris dan {df.shape[1]} kolom"


def generate_numeric_insight(df, col):
    mean = df[col].mean()
    median = df[col].median()

    if mean > median:
        return f"Distribusi {col} cenderung miring ke kanan (positively skewed)"
    elif mean < median:
        return f"Distribusi {col} cenderung miring ke kiri (negatively skewed)"
    else:
        return f"Distribusi {col} cenderung simetris"


def generate_categorical_insight(df, col):
    top = df[col].value_counts().idxmax()
    count = df[col].value_counts().max()

    return f"Kategori terbanyak pada {col} adalah '{top}' dengan jumlah {count}"


def generate_correlation_insight(corr):
    insights = []

    for col in corr.columns:
        for row in corr.index:
            value = corr.loc[row, col]

            if row != col and abs(value) > 0.5:
                insights.append(
                    f"Korelasi kuat antara {row} dan {col}: {value:.2f}"
                )
                
    if not insights:
        insights.append("Tidak ditemukan korelasi yang signifikasi antar variabel")

    return insights

def generate_target_insight(df, col, target="stroke"):
    if col not in df.columns or target not in df.columns:
        return ""

    grouped = df.groupby(target)[col].mean()

    return f"Rata-rata {col} pada stroke=1 adalah {grouped.get(1,0):.2f}, sedangkan stroke=0 adalah {grouped.get(0,0):.2f}"