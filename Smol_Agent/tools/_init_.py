"""
tools/__init__.py

Central export module for all Smol Agent tools.
"""

from .product_tools import search_product
from .product_tools import check_stock
from .product_tools import calculate_discount

from .order_tools import check_order


__all__ = [
    "search_product",
    "check_stock",
    "calculate_discount",
    "check_order"
]