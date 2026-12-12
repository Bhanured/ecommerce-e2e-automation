from pages.catalog_page import CatalogPage
from pages.shopping_cart import ShoppingCart
from test_data import product_data


def test_tag_visibility(logged_in_page):
    catalog = CatalogPage(logged_in_page)
    catalog.click_on_tag("digital")

    assert "digital" in catalog.get_tag_page_title().casefold()


def test_sort_products_a_to_z(logged_in_page):
    catalog = CatalogPage(logged_in_page)
    catalog.click_on_tag("digital")

    actual_names = catalog.get_sorted_product_names("Name: A to Z")
    expected_names = sorted(actual_names, key=str.casefold)

    assert actual_names == expected_names


def test_count_of_reviews(logged_in_page):
    shopping_cart = ShoppingCart(logged_in_page)
    catalog = CatalogPage(logged_in_page)

    product_name = product_data.CHEAP_COMPUTER["product"]
    shopping_cart.enter_product_name(product_name)
    suggestions = shopping_cart.get_the_list_of_suggestions()
    shopping_cart.click_on_matching_product_from_suggestion(
        suggestions, product_name
    )

    actual_count = catalog.get_review_count()
    catalog.click_on_reviews()
    expected_count = catalog.get_existing_reviews_count()

    assert actual_count == expected_count

