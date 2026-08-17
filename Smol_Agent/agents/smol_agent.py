from smolagents import CodeAgent

from config import MAX_STEPS, VERBOSITY_LEVEL
from llm import get_llm

from tools.product_tools import (
    search_product,
    check_stock,
    check_warranty,
    calculate_discounted_price,
)

from tools.order_tools import check_order


def create_agent():
    model = get_llm()

    tools = [
        search_product,
        check_stock,
        check_warranty,
        calculate_discounted_price,
        check_order,
    ]

    return CodeAgent(
        tools=tools,
        model=model,
        max_steps=MAX_STEPS,
        verbosity_level=VERBOSITY_LEVEL,
    )