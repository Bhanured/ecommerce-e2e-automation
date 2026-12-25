
from playwright.sync_api import expect


class ShoppingCart:
    def __init__(self, page):
        self.page = page

        # Search locators
        self.search_input = page.locator(".search-box-text")
        self.search_menu_suggestions = page.locator(".ui-menu-item")
        self.product_title = page.locator(".product-title")
        self.product_name=page.locator(".product-name")
        self.add_to_cart_button = page.locator(
            ".button-1.add-to-cart-button"
        )
        self.search_button = page.locator(".search-box-button")

        # Add-to-cart message
        self.add_to_cart_success = page.locator(
            "//p[contains(normalize-space(), "
            "'The product has been added to your')]"
        )

        # Product configuration locators
        self.processor_list = self.get_product_option_list("Processor")
        self.Ram_list = self.get_product_option_list("RAM")
        self.Hdd_list = self.get_product_option_list("HDD")
        self.Software_list = self.get_product_option_list("Software")

        self.select_sizes = page.locator(
            "//label[normalize-space()='Size']"
            "/parent::dt/following-sibling::dd[1]/select"
        )

        # Shopping cart locators
        self.shopping_cart_items = page.locator(
            "//span[normalize-space()='Shopping cart']"
        )
        self.product_name_in_shopping_cart = page.locator(".product-name")
        self.shopping_cart_items_count = page.locator(
            "//span[@class='cart-qty']"
        )
        self.product_attributes = page.locator(".attributes")
        self.shopping_cart_empty = page.locator(
            ".order-summary-content"
        )
        self.update_shopping_cart = page.locator(
            "//input[@name='updatecart']"
        )

    # --------------------------------------------------
    # Search product
    # --------------------------------------------------

    def enter_product_name(self, product_name):
        self.search_input.type(product_name)

    def get_the_list_of_suggestions(self):
        self.search_menu_suggestions.nth(0).wait_for(
            state="visible",
            timeout=5000,
        )
        return self.search_menu_suggestions.all_inner_texts()

    def click_on_matching_product_from_suggestion(
        self, list_of_PRODUCTS, actual_product_name
    ):
        for index, product in enumerate(list_of_PRODUCTS):
            if product.strip() == actual_product_name.strip():
                self.search_menu_suggestions.nth(index).click()
                return

        raise ValueError(
            f"Product '{actual_product_name}' was not found "
            f"in suggestions: {list_of_PRODUCTS}"
        )

    def get_product_title(self, product_name):
        title = self.product_title.filter(has_text=product_name)
        expect(title).to_be_visible()
        return title.inner_text()
    def get_product_name(self):
        title = self.product_name
        expect(title).to_be_visible()
        return title.inner_text()

    def click_search_button(self):
        self.search_button.click()

    # --------------------------------------------------
    # Add product to cart
    # --------------------------------------------------

    def add_product_to_cart(self, product_name):
        add_to_cart = self.page.locator(
            f"//h2[@class='product-title' "
            f"and normalize-space()='{product_name}']"
            "/ancestor::div[contains(@class,'product-item')]"
            "//input[@value='Add to cart']"
        )
        expect(add_to_cart).to_be_visible()
        add_to_cart.click()

    def click_add_to_cart(self):
        expect(self.add_to_cart_button.first).to_be_visible()
        self.add_to_cart_button.first.click()

    def is_add_to_cart_success_message_visible(self):
        expect(self.add_to_cart_success).to_be_visible()
        return self.add_to_cart_success.is_visible()

    # --------------------------------------------------
    # Select product options
    # --------------------------------------------------

    def select_processor(self, select_option):
        self.select_product_option("Processor", select_option)

    def get_product_option_list(self, option_name):
        return self.page.locator(
            f"//label[normalize-space()='{option_name}']"
            "/parent::dt/following-sibling::dd[1]/ul/li"
        )

    def select_product_option(self, option_name, select_option):
        option_list = self.get_product_option_list(option_name)
        expect(option_list.first).to_be_visible()

        list_of_options = option_list.all_inner_texts()

        for index, option in enumerate(list_of_options):
            if option.strip().startswith(select_option):
                option_list.nth(index).locator("label").click()
                return

        raise ValueError(
            f"{option_name} option '{select_option}' not found. "
            f"Available options: {list_of_options}"
        )

    def select_size(self, size_option):
        expect(self.select_sizes).to_be_visible()
        self.select_sizes.select_option(label=size_option)

    # --------------------------------------------------
    # Shopping cart navigation and header count
    # --------------------------------------------------

    def verify_items_in_shopping_cart(self, product_name):
        items_in_cart = (
            self.product_name_in_shopping_cart.all_inner_texts()
        )
        return any(
            product_name.strip() == item.strip()
            for item in items_in_cart
        )

    def click_on_shopping_cart(self):
        expect(self.shopping_cart_items).to_be_visible()
        self.shopping_cart_items.click()

    def get_count_of_items_in_cart(self):
        count = self.shopping_cart_items_count.inner_text().strip()
        return int(count.strip("() "))

    def before_get_count_of_items_in_cart(self):
        return self.get_count_of_items_in_cart()

    def verify_count_of_items(self, before_count, after_count):
        return before_count > after_count

    # --------------------------------------------------
    # Match product configurations in the cart
    # --------------------------------------------------

    def _get_matching_product_rows(
        self,
        product_name,
        processor=None,
        ram=None,
        hdd=None,
        software=None,
    ):
        """Return cart rows matching the requested configuration."""
        rows = self.page.locator("tr.cart-item-row")
        matching_rows = []

        for index in range(rows.count()):
            row = rows.nth(index)
            product_links = row.locator("a").all_inner_texts()

            if not any(
                product_name.strip() == link.strip()
                for link in product_links
            ):
                continue

            attributes_locator = row.locator(".attributes")
            attributes = (
                attributes_locator.inner_text()
                if attributes_locator.count() > 0
                else ""
            )

            if processor and f"Processor: {processor}" not in attributes:
                continue
            if ram and f"RAM: {ram}" not in attributes:
                continue
            if hdd and f"HDD: {hdd}" not in attributes:
                continue
            if software and f"Software: {software}" not in attributes:
                continue

            matching_rows.append((row, attributes))

        return matching_rows

    def _get_matching_product_row(
        self,
        product_name,
        processor=None,
        ram=None,
        hdd=None,
        software=None,
    ):
        """Find a matching row, preferring the no-software configuration."""
        matching_rows = self._get_matching_product_rows(
            product_name, processor, ram, hdd, software
        )

        if not matching_rows:
            raise ValueError(
                f"No cart row found for '{product_name}' with "
                f"Processor={processor}, RAM={ram}, HDD={hdd}, "
                f"Software={software}"
            )

        if software is not None:
            if len(matching_rows) > 1:
                raise ValueError(
                    f"Multiple cart rows match '{product_name}' "
                    f"with software '{software}'."
                )
            return matching_rows[0][0]

        # Preserve the original behavior when software is not specified.
        for row, attributes in matching_rows:
            if "Software:" not in attributes:
                return row

        if len(matching_rows) > 1:
            raise ValueError(
                f"Multiple configured rows match '{product_name}'. "
                "Pass software to identify the intended configuration."
            )

        return matching_rows[0][0]

    def _count_matching_configurations(
        self,
        product_name,
        processor=None,
        ram=None,
        hdd=None,
        software=None,
    ):
        """Count rows matching the requested configuration."""
        return len(
            self._get_matching_product_rows(
                product_name, processor, ram, hdd, software
            )
        )

    # --------------------------------------------------
    # Get product attributes
    # --------------------------------------------------

    def get_product_attributes(
        self,
        product_name,
        processor=None,
        ram=None,
        hdd=None,
        software=None,
    ):
        product_row = self._get_matching_product_row(
            product_name, processor, ram, hdd, software
        )
        attributes = product_row.locator(".attributes").inner_text()
        return attributes.splitlines()

    # --------------------------------------------------
    # Get unit price
    # --------------------------------------------------

    def get_the_price_for_item(
        self,
        product_name,
        processor=None,
        ram=None,
        hdd=None,
        software=None,
    ):
        product_row = self._get_matching_product_row(
            product_name, processor, ram, hdd, software
        )
        price = product_row.locator("td.unit-price.nobr").inner_text()
        return float(price.replace(",", "").strip())

    # --------------------------------------------------
    # Get quantity
    # --------------------------------------------------

    def get_no_of_quantity(
        self,
        product_name,
        processor=None,
        ram=None,
        hdd=None,
        software=None,
    ):
        product_row = self._get_matching_product_row(
            product_name, processor, ram, hdd, software
        )
        quantity = product_row.locator(".qty-input").input_value()
        return int(quantity)

    # --------------------------------------------------
    # Get subtotal
    # --------------------------------------------------

    def get_subtotal(
        self,
        product_name,
        processor=None,
        ram=None,
        hdd=None,
        software=None,
    ):
        product_row = self._get_matching_product_row(
            product_name, processor, ram, hdd, software
        )
        subtotal = product_row.locator(".subtotal").inner_text()
        return float(subtotal.replace(",", "").strip())

    # --------------------------------------------------
    # Remove exact product configuration from cart
    # --------------------------------------------------

    def remove_cart_checkbox(
        self,
        product_name,
        processor=None,
        ram=None,
        hdd=None,
        software=None,
    ):
        """Remove one matching configured product row from the cart."""
        matching_before = self._count_matching_configurations(
            product_name, processor, ram, hdd, software
        )

        if matching_before == 0:
            raise ValueError(
                f"No matching cart row exists for '{product_name}'."
            )

        row = self._get_matching_product_row(
            product_name, processor, ram, hdd, software
        )

        remove_checkbox = row.locator(
            "td.remove-from-cart input[type='checkbox']"
        )

        expect(remove_checkbox).to_be_visible()
        remove_checkbox.check()

        expect(self.update_shopping_cart).to_be_visible()
        self.update_shopping_cart.click()

        # Confirm that the selected row was removed.
        remaining = self._count_matching_configurations(
            product_name, processor, ram, hdd, software
        )

        assert remaining == matching_before - 1, (
            f"Expected matching rows to decrease from "
            f"{matching_before} to {matching_before - 1}, "
            f"but found {remaining} after removal."
        )
