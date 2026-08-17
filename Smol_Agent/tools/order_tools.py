from smolagents import tool

from config import ORDER_DATASET
from utils import load_csv


@tool
def check_order(order_id: str) -> str:
    """
    Check the status and details of an order from orders.csv.

    Args:
        order_id: Order ID such as ORD0001.

    Returns:
        Order information from the dataset.
    """

    df = load_csv(ORDER_DATASET)

    if df.empty:
        return "Order dataset is empty."

    order_id = order_id.upper().strip()

    matches = df[
        df["Order_ID"]
        .astype(str)
        .str.upper()
        == order_id
    ]

    if matches.empty:
        return f"Order '{order_id}' not found in the order dataset."

    return matches.to_string(index=False)