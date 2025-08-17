from . import customer, address, restaurant, menu_category, menu_item, ingredient, menu_item_ingredient, inventory, promotion, promo_use, order, order_item, payment, review
from ..dependencies.database import engine

def index():
    customer.Base.metadata.create_all(engine)
    address.Base.metadata.create_all(engine)
    restaurant.Base.metadata.create_all(engine)
    menu_category.Base.metadata.create_all(engine)
    menu_item.Base.metadata.create_all(engine)
    ingredient.Base.metadata.create_all(engine)
    menu_item_ingredient.Base.metadata.create_all(engine)
    inventory.Base.metadata.create_all(engine)
    promotion.Base.metadata.create_all(engine)
    promo_use.Base.metadata.create_all(engine)
    order.Base.metadata.create_all(engine)
    order_item.Base.metadata.create_all(engine)
    payment.Base.metadata.create_all(engine)
    review.Base.metadata.create_all(engine)
