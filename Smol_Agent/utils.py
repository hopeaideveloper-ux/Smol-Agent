import pandas as pd


def load_csv(path):

    try:

        return pd.read_csv(path)

    except FileNotFoundError:

        print(f"Dataset not found: {path}")

        return pd.DataFrame()


def normalize_text(value):

    return str(value).strip().lower()


def dataframe_to_records(df):

    if df.empty:
        return []

    return df.to_dict(orient="records")


def format_records(records):

    if not records:
        return "No records found."

    output = []

    for record in records:

        output.append(
            " | ".join(
                f"{key}: {value}"
                for key, value in record.items()
            )
        )

    return "\n".join(output)