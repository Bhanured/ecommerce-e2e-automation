
from playwright.sync_api import Page, expect


class checkOut:

    def __init__(self, page: Page):
        self.page = page

        # Billing address
        self.billing_address_dropdown = page.locator("#billing-address-select")
        self.first_name = page.locator("#BillingNewAddress_FirstName")
        self.last_name = page.locator("#BillingNewAddress_LastName")
        self.email = page.locator("#BillingNewAddress_Email")
        self.country = page.locator("#BillingNewAddress_CountryId")
        self.city = page.locator("#BillingNewAddress_City")
        self.address1 = page.locator("#BillingNewAddress_Address1")
        self.zip_code = page.locator("#BillingNewAddress_ZipPostalCode")
        self.phone_number = page.locator("#BillingNewAddress_PhoneNumber")

        self.billing_continue_button = page.locator(
            "#billing-buttons-container input.button-1"
        )

        # Billing validation messages
        self.first_name_error = page.locator(
            ".field-validation-error"
        ).filter(has_text="First name is required.")

        self.last_name_error = page.locator(
            ".field-validation-error"
        ).filter(has_text="Last name is required.")

        self.email_error = page.locator(
            ".field-validation-error"
        ).filter(has_text="Email is required.")

        # Shipping address
        self.shipping_address_dropdown = page.locator(
            "#shipping-address-select"
        )
        self.shipping_continue_button = page.locator(
            "#shipping-buttons-container input.button-1"
        )

        # Shipping method
        self.shipping_method_options = page.locator(
            "input[name='shippingoption']"
        )
        self.shipping_method_continue_button = page.locator(
            "#shipping-method-buttons-container input.button-1"
        )

        # Payment method
        self.payment_method_options = page.locator(
            "input[name='paymentmethod']"
        )
        self.payment_method_continue_button = page.locator(
            "#payment-method-buttons-container input.button-1"
        )

        # Payment information
        self.payment_info_continue_button = page.locator(
            "#payment-info-buttons-container input.button-1"
        )

        # Order confirmation
        self.confirm_order_button = page.locator(
            "#confirm-order-buttons-container input.button-1"
        )
        self.confirm_order_message = page.locator(
            ".section.order-completed .title strong"
        )

    def opencheckout(self):
        self.page.goto("/onepagecheckout")

    def get_list_of_aaddress(self):
        expect(self.billing_address_dropdown).to_be_visible()

    def select_billing_address(self, address_name):
        expect(self.billing_address_dropdown).to_be_visible()
        self.billing_address_dropdown.select_option(label=address_name)

    def fill_billing_address(self, address_details):
        self.first_name.fill(address_details["first_name"])
        self.last_name.fill(address_details["last_name"])
        self.email.fill(address_details["email"])
        self.select_country_value(address_details["country"])
        self.city.fill(address_details["city"])
        self.address1.fill(address_details["address1"])
        self.zip_code.fill(address_details["zip_code"])
        self.phone_number.fill(address_details["phone_number"])

    def select_country_value(self, country_value):
        self.country.select_option(value=country_value)

    def click_continue(self):
        expect(self.billing_continue_button).to_be_visible()
        expect(self.billing_continue_button).to_be_enabled()
        self.billing_continue_button.click()

    def capture_billing_address_errors(self):
        errors = {}

        error_locators = {
            "first_name": self.first_name_error,
            "last_name": self.last_name_error,
            "email": self.email_error,
        }

        for field_name, locator in error_locators.items():
            if locator.count() > 0 and locator.first.is_visible():
                errors[field_name] = locator.first.inner_text().strip()

        return errors

    def select_existing_or_create_new_address(
        self, address_name, address_details
    ):
        self.select_billing_address(address_name)

        if address_name == "New Address":
            self.fill_billing_address(address_details)

    def select_shipping_address(self, address_name):
        expect(self.shipping_address_dropdown).to_be_visible()
        self.shipping_address_dropdown.select_option(label=address_name)

        expect(self.shipping_continue_button).to_be_enabled()
        self.shipping_continue_button.click()

        expect(self.shipping_method_continue_button).to_be_visible()

    def select_shiipping_method(self, method_name):
        expect(self.shipping_method_options.first).to_be_visible()

        available_options = self.shipping_method_options.evaluate_all(
            """elements => elements.map(e => ({
                id: e.id,
                value: e.value,
                label: e.id
                    ? Array.from(document.querySelectorAll(
                        `label[for="${e.id}"]`
                      )).map(label => label.innerText.trim()).join(" ")
                    : ""
            }))"""
        )

        selected = False

        for index in range(self.shipping_method_options.count()):
            option = self.shipping_method_options.nth(index)
            option_id = option.get_attribute("id")
            option_value = option.get_attribute("value")

            labels = (
                self.page.locator(f"label[for='{option_id}']")
                if option_id
                else self.page.locator(
                    f"input[name='shippingoption'][value='{option_value}']"
                )
            )

            label_text = " ".join(
                text.strip() for text in labels.all_inner_texts()
            )

            if (
                method_name.lower() in label_text.lower()
                or (
                    option_value
                    and method_name.lower() in option_value.lower()
                )
            ):
                option.check(force=True)
                selected = True
                break

        if not selected:
            raise AssertionError(
                f"Shipping method '{method_name}' not found. "
                f"Available options: {available_options}"
            )

        expect(self.shipping_method_continue_button).to_be_enabled()
        self.shipping_method_continue_button.click()

        expect(self.payment_method_continue_button).to_be_visible()

    def select_payment_methods(self, method_name):
        expect(self.payment_method_options.first).to_be_visible()

        available_options = self.payment_method_options.evaluate_all(
            """elements => elements.map(e => ({
                id: e.id,
                value: e.value,
                label: e.id
                    ? Array.from(document.querySelectorAll(
                        `label[for="${e.id}"]`
                      )).map(label => label.innerText.trim()).join(" ")
                    : ""
            }))"""
        )

        selected = False

        for index in range(self.payment_method_options.count()):
            option = self.payment_method_options.nth(index)
            option_id = option.get_attribute("id")
            option_value = option.get_attribute("value")

            labels = (
                self.page.locator(f"label[for='{option_id}']")
                if option_id
                else self.page.locator(
                    f"input[name='paymentmethod'][value='{option_value}']"
                )
            )

            # Read text from all matching labels to avoid strict-mode errors.
            label_text = " ".join(
                text.strip() for text in labels.all_inner_texts()
            )

            if (
                method_name.lower() in label_text.lower()
                or (
                    option_value
                    and method_name.lower() in option_value.lower()
                )
            ):
                option.check(force=True)
                selected = True
                break

        if not selected:
            raise AssertionError(
                f"Payment method '{method_name}' not found. "
                f"Available options: {available_options}"
            )

        expect(self.payment_method_continue_button).to_be_enabled()
        self.payment_method_continue_button.click()

        expect(self.payment_info_continue_button).to_be_visible()

    def click_ON_button2_payment(self):
        expect(self.payment_info_continue_button).to_be_visible()
        expect(self.payment_info_continue_button).to_be_enabled()
        self.payment_info_continue_button.click()

        expect(self.confirm_order_button).to_be_visible()

    def confirm_order(self):
        expect(self.confirm_order_button).to_be_visible()
        expect(self.confirm_order_button).to_be_enabled()
        self.confirm_order_button.click()

        expect(self.confirm_order_message).to_be_visible(timeout=15000)

    def capture_success_messageof_order(self):
        expect(self.confirm_order_message).to_be_visible(timeout=15000)
        return self.confirm_order_message.is_visible()
