"""Page objects for SCM Lite."""
from .login_page import LoginPage
from .launchpad_page import LaunchpadPage, MANAGE_PURCHASE_ORDERS, SALES_ORDER_FULFILMENT, STOCK_OVERVIEW
from .purchase_order_page import PurchaseOrderPage
from .sales_order_page import SalesOrderPage
from .stock_overview_page import StockOverviewPage

__all__ = [
    "LoginPage",
    "LaunchpadPage",
    "PurchaseOrderPage",
    "SalesOrderPage",
    "StockOverviewPage",
    "MANAGE_PURCHASE_ORDERS",
    "SALES_ORDER_FULFILMENT",
    "STOCK_OVERVIEW",
]
