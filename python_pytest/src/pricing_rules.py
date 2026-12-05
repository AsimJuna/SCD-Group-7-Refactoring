
import math
from abc import ABC, abstractmethod

from model_objects import Discount, SpecialOfferType


class PricingRule(ABC):

    @abstractmethod
    def calculate_discount(self, quantity, unit_price):
        pass


class ThreeForTwoRule(PricingRule):

    def __init__(self, product, argument=0):
        self.product = product

    def calculate_discount(self, quantity, unit_price):
        quantity_as_int = int(quantity)

        if quantity_as_int <= 2:
            return None

        number_of_groups = math.floor(quantity_as_int / 3)

        discount_amount = quantity * unit_price - (
            number_of_groups * 2 * unit_price
            + quantity_as_int % 3 * unit_price
        )

        return Discount(self.product, "3 for 2", -discount_amount)


class PercentageDiscountRule(PricingRule):

    def __init__(self, product, percentage):
        self.product = product
        self.percentage = percentage

    def calculate_discount(self, quantity, unit_price):
        discount_amount = (
            quantity * unit_price * self.percentage / 100.0
        )

        return Discount(
            self.product,
            str(self.percentage) + "% off",
            -discount_amount
        )


class TwoForAmountRule(PricingRule):

    def __init__(self, product, offer_price):
        self.product = product
        self.offer_price = offer_price

    def calculate_discount(self, quantity, unit_price):
        quantity_as_int = int(quantity)

        if quantity_as_int < 2:
            return None

        total = (
            self.offer_price * (quantity_as_int / 2)
            + quantity_as_int % 2 * unit_price
        )

        discount_amount = unit_price * quantity - total

        return Discount(
            self.product,
            "2 for " + str(self.offer_price),
            -discount_amount
        )


class FiveForAmountRule(PricingRule):

    def __init__(self, product, offer_price):
        self.product = product
        self.offer_price = offer_price

    def calculate_discount(self, quantity, unit_price):
        quantity_as_int = int(quantity)

        if quantity_as_int < 5:
            return None

        number_of_groups = math.floor(quantity_as_int / 5)

        discount_total = unit_price * quantity - (
            self.offer_price * number_of_groups
            + quantity_as_int % 5 * unit_price
        )

        return Discount(
            self.product,
            "5 for " + str(self.offer_price),
            -discount_total
        )


def create_pricing_rule(offer_type, product, argument):
    rule_types = {
        SpecialOfferType.THREE_FOR_TWO: ThreeForTwoRule,
        SpecialOfferType.TEN_PERCENT_DISCOUNT: PercentageDiscountRule,
        SpecialOfferType.TWO_FOR_AMOUNT: TwoForAmountRule,
        SpecialOfferType.FIVE_FOR_AMOUNT: FiveForAmountRule,
    }

    rule_class = rule_types[offer_type]
    return rule_class(product, argument)
