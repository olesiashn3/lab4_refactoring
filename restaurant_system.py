from abc import ABC, abstractmethod
from typing import List


class Customer:
    def __init__(self, name: str):
        self.name = name


class Dish:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price


class Menu:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish: Dish):
        self.dishes.append(dish)

    def contains_dish(self, dish: Dish) -> bool:
        return dish in self.dishes


class Order(ABC):
    def __init__(self, order_id: int, customer: Customer, dishes: List[Dish]):
        self.order_id = order_id
        self.customer = customer
        self.dishes = dishes

    @abstractmethod
    def get_type(self) -> str:
        pass


class RegularOrder(Order):
    def get_type(self) -> str:
        return "Regular"


class BulkOrder(Order):
    def get_type(self) -> str:
        return "Bulk"


class OrderFactory:
    _id_counter = 1

    @classmethod
    def create_order(cls, order_type: str, customer: Customer, dishes: List[Dish]) -> Order:
        if not customer:
            raise ValueError("Customer is required to create an order.")

        order_id = cls._id_counter
        cls._id_counter += 1

        if order_type.lower() == "bulk":
            return BulkOrder(order_id, customer, dishes)
        return RegularOrder(order_id, customer, dishes)



class OrderDatabase:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(OrderDatabase, cls).__new__(cls)
            cls._instance.orders = []
        return cls._instance

    def save_order(self, order: Order):
        self.orders.append(order)


class OrderObserver(ABC):
    @abstractmethod
    def update(self, order: Order):
        pass


class Kitchen(OrderObserver):
    def __init__(self):
        self.received_orders = []

    def update(self, order: Order):
        self.received_orders.append(order)


class KitchenNotifier:
    def __init__(self):
        self._observers: List[OrderObserver] = []

    def attach(self, observer: OrderObserver):
        self._observers.append(observer)

    def notify(self, order: Order):
        for observer in self._observers:
            observer.update(order)