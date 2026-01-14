from .products import router as products_router
from .sales import router as sales_router
from .inventory import router as inventory_router

# Bundle all the routers in a list for easier access
routers = [
    products_router,
    sales_router,
    inventory_router
]
