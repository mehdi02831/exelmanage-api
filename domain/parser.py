import pandas as pd

def parse_file(file_bytes: bytes, filename: str) -> pd.DataFrame:
    if filename.endswith(".csv"):
        from io import StringIO
        return pd.read_csv(StringIO(file_bytes.decode("utf-8")))
    else:
        from io import BytesIO
        return pd.read_excel(BytesIO(file_bytes))