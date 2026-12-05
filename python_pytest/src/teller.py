
from model_objects import Offer
from receipt import Receipt
from pricing_rules import create_pricing_rule


class Teller:

    def __init__(self, catalog):
        self.catalog = catalog
        self.offers = {}

    def add_special_offer(self, offer_type, product, argument):
        pricing_rule = create_pricing_rule(offer_type, product, argument)
        self.offers[product] = Offer(
            offer_type, product, argument, pricing_rule
        )

    def checks_out_articles_from(self, the_cart):
        receipt = Receipt()

        self._add_cart_items_to_receipt(the_cart, receipt)
        self._apply_special_offers(the_cart, receipt)

        return receipt

    def _add_cart_items_to_receipt(self, the_cart, receipt):
        for product_quantity in the_cart.items:
            self._add_product_to_receipt(product_quantity, receipt)

    def _add_product_to_receipt(self, product_quantity, receipt):
        product = product_quantity.product
        quantity = product_quantity.quantity
        unit_price = self.catalog.unit_price(product)
        total_price = quantity * unit_price

        receipt.add_product(
            product, quantity, unit_price, total_price
        )

    def _apply_special_offers(self, the_cart, receipt):
        the_cart.handle_offers(receipt, self.offers, self.catalog)

    def product_with_name(self, name):
        return self.catalog.products.get(name, None)
