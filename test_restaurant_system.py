import pytest
from restaurant_system import (
    Customer, Dish, Menu, OrderFactory, OrderDatabase,
    KitchenNotifier, Kitchen, RegularOrder, BulkOrder
)


def test_add_dish_to_menu():
    menu = Menu()
    dish = Dish("Pizza", 150)
    menu.add_dish(dish)
    assert menu.contains_dish(dish) is True


def test_empty_menu():
    menu = Menu()
    dish = Dish("Burger", 100)
    assert menu.contains_dish(dish) is False


def test_customer_association():
    customer = Customer("Olesia")
    dish = Dish("Pasta", 120)
    order = OrderFactory.create_order("regular", customer, [dish])
    assert order.customer.name == "Olesia"
    assert len(order.dishes) == 1


def test_create_order_without_customer_fails():
    dish = Dish("Salad", 90)
    with pytest.raises(ValueError, match="Customer is required"):
        OrderFactory.create_order("regular", None, [dish])


def test_factory_creates_regular_order():
    customer = Customer("Ivan")
    order = OrderFactory.create_order("regular", customer, [])
    assert isinstance(order, RegularOrder)
    assert order.get_type() == "Regular"


def test_factory_creates_bulk_order():
    customer = Customer("Corporate Team")
    order = OrderFactory.create_order("bulk", customer, [])
    assert isinstance(order, BulkOrder)
    assert order.get_type() == "Bulk"


def test_database_is_singleton():
    db1 = OrderDatabase()
    db2 = OrderDatabase()
    assert db1 is db2


def test_save_order_to_database():
    db = OrderDatabase()
    initial_count = len(db.orders)
    customer = Customer("Anna")
    order = OrderFactory.create_order("regular", customer, [])
    db.save_order(order)
    assert len(db.orders) == initial_count + 1
    assert db.orders[-1] == order


def test_kitchen_notifier_attaches_observer():
    notifier = KitchenNotifier()
    kitchen = Kitchen()
    notifier.attach(kitchen)
    assert kitchen in notifier._observers


def test_kitchen_is_notified_of_new_order():
    notifier = KitchenNotifier()
    kitchen = Kitchen()
    notifier.attach(kitchen)

    customer = Customer("Petro")
    order = OrderFactory.create_order("regular", customer, [])

    notifier.notify(order)

    assert len(kitchen.received_orders) == 1
    assert kitchen.received_orders[0] == order