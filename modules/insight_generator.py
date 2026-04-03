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

def generate_summary(df):
    return f"Dataset memiliki {df.shape[0]} baris dan {df.shape[1]} kolom"