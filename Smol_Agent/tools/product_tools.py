import pandas as pd
from smolagents import tool

from config import PRODUCT_DATASET
from utils import load_csv


@tool
def search_product(product_name: str) -> str:
    """
    Search for a product in products.csv.

    Args:
        product_name: Name of the product to search for.

    Returns:
        Product details from the dataset.
    """

    df = load_csv(PRODUCT_DATASET)

    if df.empty:
        return "Product dataset is empty."

    matches = df[
        df["Product_Name"]
        .astype(str)
        .str.contains(product_name.strip(), case=False, na=False)
    ]

    if matches.empty:
        return f"Product '{product_name}' not found in the product dataset."

    row = matches.iloc[0]

    return (
        f"Product ID: {row['Product_ID']}\n"
        f"Product Name: {row['Product_Name']}\n"
        f"Category: {row['Category']}\n"
        f"Brand: {row['Brand']}\n"
        f"Price: ₹{row['Price']}\n"
        f"Stock: {row['Stock']}\n"
        f"Warranty: {row['Warranty']}\n"
        f"Rating: {row['Rating']}"
    )

@tool
def check_stock(product_name: str) -> str:
    """
    Check the stock quantity of a product from products.csv.

    Args:
        product_name: Product name.

    Returns:
        Product stock information from the dataset.
    """

    df = load_csv(PRODUCT_DATASET)

    if df.empty:
        return "Product dataset is empty."

    product_name = product_name.strip()

    matches = df[
        df["Product_Name"]
        .astype(str)
        .str.contains(product_name, case=False, na=False)
    ]

    if matches.empty:
        return f"Product '{product_name}' not found in the product dataset."

    row = matches.iloc[0]

    return (
        f"Product: {row['Product_Name']}\n"
        f"Stock: {row['Stock']}"
    )


@tool
def check_warranty(product_name: str) -> str:
    """
    Check the warranty period of a product from products.csv.

    Args:
        product_name: Product name.

    Returns:
        Warranty information from the dataset.
    """

    df = load_csv(PRODUCT_DATASET)

    if df.empty:
        return "Product dataset is empty."

    product_name = product_name.strip()

    matches = df[
        df["Product_Name"]
        .astype(str)
        .str.contains(product_name, case=False, na=False)
    ]

    if matches.empty:
        return f"Product '{product_name}' not found in the product dataset."

    row = matches.iloc[0]

    return (
        f"Product: {row['Product_Name']}\n"
        f"Warranty: {row['Warranty']}"
    )


@tool
def calculate_discounted_price(
    product_name: str,
    discount_percent: float
) -> str:
    """
    Calculate the discounted price of a product using its price from products.csv.

    Args:
        product_name: Product name.
        discount_percent: Discount percentage.

    Returns:
        Original price and discounted price.
    """

    df = load_csv(PRODUCT_DATASET)

    if df.empty:
        return "Product dataset is empty."

    product_name = product_name.strip()

    matches = df[
        df["Product_Name"]
        .astype(str)
        .str.contains(product_name, case=False, na=False)
    ]

    if matches.empty:
        return f"Product '{product_name}' not found in the product dataset."

    row = matches.iloc[0]

    price = float(row["Price"])
    discount = float(discount_percent)

    discounted_price = price - (price * discount / 100)

    return (
        f"Product: {row['Product_Name']}\n"
        f"Original Price: ₹{price:.2f}\n"
        f"Discount: {discount:.2f}%\n"
        f"Discounted Price: ₹{discounted_price:.2f}"
    )