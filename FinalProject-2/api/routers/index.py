# from api.controllers import menu_categories, menu_items
# from api.controllers import payment

# from . import orders, order_details


# def load_routes(app):
#     app.include_router(orders.router)
#     app.include_router(order_details.router)
#     app.include_router(menu_items.router)
#     app.include_router(menu_categories.router)
#     app.include_router(payment.router)
#     app.include_router(payment.router)
#     app.include_router(payment.router)
#     app.include_router(payment.router)
#     app.include_router(payment.router)
#     app.include_router(payment.router)


from .orders import router as orders_router
from .order_details import router as order_details_router
from .menu_items import router as menu_items
from .menu_categorie import router as menu_categories
from .restaurants import router as restaurants
from .promotions import router as promotions
from .inventory import router as inventory
from .reviews import router as reviews
from .customers import router as customers
from .ingredients import router as ingredients
from .menu_item_ingredients import router as menu_item_ingredients
from .address import router as address
from .payment import router as payment




def load_routes(app):
    app.include_router(orders_router)
    app.include_router(order_details_router)
    app.include_router(menu_items)
    app.include_router(menu_categories)
    app.include_router(restaurants)
    app.include_router(promotions)
    app.include_router(inventory)
    app.include_router(reviews)
    app.include_router(customers)
    app.include_router(ingredients)
    app.include_router(menu_item_ingredients)
    app.include_router(address)
    app.include_router(payment)



