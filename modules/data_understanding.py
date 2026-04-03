def detect_column_types(df):
    numeric = df.select_dtypes(include=['int64', 'float64']).columns
    categorical = df.select_dtypes(include=['object']).columns
    
    return {
        "numeric": list(numeric),
        "categorical": list(categorical)
    }