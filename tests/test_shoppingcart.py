
import pytest
from playwright.sync_api import expect

from pages.shopping_cart import ShoppingCart
from test_data.product_data import CHEAP_COMPUTER


# --------------------------------------------------
# Helpers — only for the configured computer tests
# --------------------------------------------------

def get_configuration_quantity(shoppingcart):
    """Return the quantity of the matching computer configuration."""
    try:
        return shoppingcart.get_no_of_quantity(
            CHEAP_COMPUTER["product"],
            CHEAP_COMPUTER["processor"],
            CHEAP_COMPUTER["ram"],
            CHEAP_COMPUTER["hdd"],
        )
    except ValueError:
        return 0


def add_cheap_computer_to_cart(shoppingcart):
    """Search for and add the configured computer."""
    shoppingcart.enter_product_name(CHEAP_COMPUTER["product"])
    shoppingcart.click_search_button()
    shoppingcart.add_product_to_cart(CHEAP_COMPUTER['product'])

    shoppingcart.select_product_option(
        "Processor", CHEAP_COMPUTER["processor"]
    )
    shoppingcart.select_product_option(
        "RAM", CHEAP_COMPUTER["ram"]
    )
    shoppingcart.select_product_option(
        "HDD", CHEAP_COMPUTER["hdd"]
    )
    software = CHEAP_COMPUTER.get("software")
    if software:
        shoppingcart.select_product_option("Software", software)




def verify_cheap_computer_configuration(shoppingcart):
    """Verify the selected computer configuration."""
    attributes = shoppingcart.get_product_attributes(
        CHEAP_COMPUTER["product"],
        CHEAP_COMPUTER["processor"],
        CHEAP_COMPUTER["ram"],
        CHEAP_COMPUTER["hdd"],
    )

    assert any(
        f"Processor: {CHEAP_COMPUTER['processor']}" in item
        for item in attributes
    )
    assert any(
        f"RAM: {CHEAP_COMPUTER['ram']}" in item
        for item in attributes
    )
    assert any(
        f"HDD: {CHEAP_COMPUTER['hdd']}" in item
        for item in attributes
    )


# --------------------------------------------------
# Your original tests — kept unchanged
# --------------------------------------------------

@pytest.mark.order(10)
def test_search_the_product(logged_in_page):
    shoppingcart = ShoppingCart(logged_in_page)

    #shoppingcart.enter_product_name(CHEAP_COMPUTER["product"])
    #shoppingcart.click_search_button()
    shoppingcart.enter_product_name(CHEAP_COMPUTER["product"])
    shoppingcart.click_on_matching_product_from_suggestion(shoppingcart.get_the_list_of_suggestions(),CHEAP_COMPUTER["product"])
    assert shoppingcart.get_product_name() == CHEAP_COMPUTER["product"]


@pytest.mark.order(11)
def test_verify_add_to_cart(logged_in_page):
    shoppingcart = ShoppingCart(logged_in_page)

    shoppingcart.enter_product_name(CHEAP_COMPUTER["product"])
    shoppingcart.click_search_button()
    shoppingcart.add_product_to_cart(CHEAP_COMPUTER['product'])
    shoppingcart.click_add_to_cart()

    assert shoppingcart.is_add_to_cart_success_message_visible()


@pytest.mark.order(12)
def test_add_cart_to_by_selecting_items(logged_in_page):
    shoppingcart = ShoppingCart(logged_in_page)

    shoppingcart.enter_product_name(CHEAP_COMPUTER["product"])
    shoppingcart.click_search_button()
    shoppingcart.add_product_to_cart(CHEAP_COMPUTER['product'])
   

    shoppingcart.select_product_option(
        "Processor", CHEAP_COMPUTER["processor"]
    )
    shoppingcart.select_product_option(
        "RAM", CHEAP_COMPUTER["ram"]
    )
    shoppingcart.select_product_option(
        "HDD", CHEAP_COMPUTER["hdd"]
    )
    

    shoppingcart.click_add_to_cart()
    assert shoppingcart.is_add_to_cart_success_message_visible()


@pytest.mark.order(13)
def test_add_cart_to_by_selecting_item_book(logged_in_page):
    shoppingcart = ShoppingCart(logged_in_page)

    shoppingcart.enter_product_name("Computing and Internet")
    shoppingcart.click_search_button()
    shoppingcart.add_product_to_cart("Computing and Internet")
    assert shoppingcart.is_add_to_cart_success_message_visible()


@pytest.mark.order(14)
def test_add_cart_to_by_selecting_shoes(logged_in_page):
    shoppingcart = ShoppingCart(logged_in_page)

    shoppingcart.enter_product_name("Blue and green Sneaker")
    shoppingcart.click_search_button()
    shoppingcart.add_product_to_cart("Blue and green Sneaker")
    shoppingcart.select_size("11")
    shoppingcart.click_add_to_cart()
    assert shoppingcart.is_add_to_cart_success_message_visible()


# --------------------------------------------------
# Shopping cart verification tests
# --------------------------------------------------

@pytest.mark.order(15)
def test_shopping_cart_items_present(logged_in_page):
    shoppingcart = ShoppingCart(logged_in_page)

    add_cheap_computer_to_cart(shoppingcart)
    
    shoppingcart.click_on_shopping_cart()

    assert shoppingcart.verify_items_in_shopping_cart(
        CHEAP_COMPUTER["product"]
    )


@pytest.mark.order(16)
def test_verify_price(logged_in_page):
    shoppingcart = ShoppingCart(logged_in_page)

    add_cheap_computer_to_cart(shoppingcart)
    shoppingcart.click_on_shopping_cart()

    actual_price = shoppingcart.get_the_price_for_item(
        CHEAP_COMPUTER["product"],
        CHEAP_COMPUTER["processor"],
        CHEAP_COMPUTER["ram"],
        CHEAP_COMPUTER["hdd"],
    )

    assert actual_price == CHEAP_COMPUTER["expected_price"]


@pytest.mark.order(17)
def test_shopping_cart_quantity(logged_in_page):
    shoppingcart = ShoppingCart(logged_in_page)

    add_cheap_computer_to_cart(shoppingcart)
    shoppingcart.click_on_shopping_cart()

    quantity = get_configuration_quantity(shoppingcart)

    assert quantity >= 1, (
        f"Expected computer quantity to be at least 1, got {quantity}"
    )


@pytest.mark.order(18)
def test_subtotal(logged_in_page):
    shoppingcart = ShoppingCart(logged_in_page)

    add_cheap_computer_to_cart(shoppingcart)
    shoppingcart.click_on_shopping_cart()

    quantity = get_configuration_quantity(shoppingcart)

    price = shoppingcart.get_the_price_for_item(
        CHEAP_COMPUTER["product"],
        CHEAP_COMPUTER["processor"],
        CHEAP_COMPUTER["ram"],
        CHEAP_COMPUTER["hdd"],
    )

    subtotal = shoppingcart.get_subtotal(
        CHEAP_COMPUTER["product"],
        CHEAP_COMPUTER["processor"],
        CHEAP_COMPUTER["ram"],
        CHEAP_COMPUTER["hdd"],
    )

    assert subtotal == pytest.approx(price * quantity)


@pytest.mark.order(19)
def test_remove_cart(logged_in_page):
    shoppingcart = ShoppingCart(logged_in_page)

    add_cheap_computer_to_cart(shoppingcart)
    shoppingcart.click_on_shopping_cart()

    verify_cheap_computer_configuration(shoppingcart)

    price_before = shoppingcart.get_the_price_for_item(
        CHEAP_COMPUTER["product"],
        CHEAP_COMPUTER["processor"],
        CHEAP_COMPUTER["ram"],
        CHEAP_COMPUTER["hdd"],
    )

    assert price_before == CHEAP_COMPUTER["expected_price"]

    quantity_before = get_configuration_quantity(shoppingcart)
    assert quantity_before >= 1

    shoppingcart.remove_cart_checkbox(
        CHEAP_COMPUTER["product"],
        CHEAP_COMPUTER["processor"],
        CHEAP_COMPUTER["ram"],
        CHEAP_COMPUTER["hdd"],
    )

    remaining_quantity = get_configuration_quantity(shoppingcart)

    assert remaining_quantity == 0, (
        f"Expected the selected configuration to be removed, "
        f"but quantity is {remaining_quantity}"
    )
