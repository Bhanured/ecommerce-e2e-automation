from pages.catalog_page import CatalogPage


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

