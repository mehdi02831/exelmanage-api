import pandas as pd

def clean_numeric(df: pd.DataFrame) -> pd.DataFrame:
    for col in df.columns:
        if df[col].dtype == object:
            cleaned = df[col].astype(str).str.replace(r'[\$,£€\s]', '', regex=True)
            try:
                df[col] = pd.to_numeric(cleaned)
            except Exception:
                pass
    return df

def analyse(df: pd.DataFrame) -> dict:
    result = {}

    df = clean_numeric(df)

    # Summary
    result["summary"] = {
        "rows": len(df),
        "columns": list(df.columns),
        "column_count": len(df.columns)
    }

    # Numeric columns only
    numeric_cols = df.select_dtypes(include="number")

    if numeric_cols.empty:
        result["numeric_analysis"] = {}
        result["top_performer"] = None
        result["worst_performer"] = None
        result["verdict"] = "No numeric data found to analyse."
        result["monthly_trend"] = None
        return result

    # Numeric analysis
    totals = numeric_cols.sum().to_dict()
    means = numeric_cols.mean().round(2).to_dict()
    result["numeric_analysis"] = {
        "totals": totals,
        "averages": means
    }

    # Find main value column
    keywords = ["revenue", "amount", "sales", "profit", "total", "income", "price", "value"]
    main_col = None
    for col in numeric_cols.columns:
        if any(k in col.lower() for k in keywords):
            main_col = col
            break
    if not main_col:
        main_col = numeric_cols.columns[0]

    # Top & worst performer
    top_idx = df[main_col].idxmax()
    worst_idx = df[main_col].idxmin()
    result["top_performer"] = {
        "row": {k: str(v) for k, v in df.loc[top_idx].to_dict().items()},
        "value": float(df[main_col][top_idx]),
        "column_used": main_col
    }
    result["worst_performer"] = {
        "row": {k: str(v) for k, v in df.loc[worst_idx].to_dict().items()},
        "value": float(df[main_col][worst_idx]),
        "column_used": main_col
    }

    # Monthly trend
    date_col = None
    for col in df.columns:
        if "date" in col.lower() or "month" in col.lower() or "time" in col.lower():
            date_col = col
            break

    if date_col:
        try:
            df[date_col] = pd.to_datetime(df[date_col])
            trend = df.groupby(df[date_col].dt.to_period("M"))[main_col].sum()
            result["monthly_trend"] = [
                {"month": str(k), "total": float(v)}
                for k, v in trend.items()
            ]
        except Exception:
            result["monthly_trend"] = None
    else:
        result["monthly_trend"] = None

    # Verdict
    net = totals.get(main_col, 0)
    result["verdict"] = (
        f"Net {main_col} is {net:,.2f}. "
        f"{'Positive — looks profitable.' if net > 0 else 'Negative — you are losing money.'}"
    )

    return result