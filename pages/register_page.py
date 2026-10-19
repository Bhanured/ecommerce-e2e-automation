
from playwright.sync_api import Page


class RegisterPage:
    def __init__(self, page: Page):
        self.page = page

        # Registration page
        self.register_heading = page.locator(
            "h1:has-text('Register')"
        )

        # Gender options
        self.male_radio = page.locator("#gender-male")
        self.female_radio = page.locator("#gender-female")

        # Registration fields
        self.first_name = page.get_by_label("First name:")
        self.last_name = page.get_by_label("Last name:")
        self.email = page.get_by_label("Email:")
        self.password = page.locator("#Password")
        self.confirm_password = page.locator("#ConfirmPassword")

        # Register button
        self.register_button = page.locator("#register-button")

        # Registration result messages
        self.register_existing_user = page.locator(
            ".validation-summary-errors"
        )
        self.registration_success_message = page.locator(
            "div.result"
        )

        # Validation error messages
        self.first_name_error = page.locator(
            "span[for='FirstName']"
        )
        self.last_name_error = page.locator(
            "span[for='LastName']"
        )
        self.email_error = page.locator(
            "span[for='Email']"
        )
        self.password_error = page.locator(
            "span[for='Password']"
        )
        self.confirm_password_error = page.locator(
            "span[for='ConfirmPassword']"
        )

    # Navigation
    def open(self):
        self.page.goto("/register")

    # Gender selection
    def select_male(self):
        self.male_radio.check()

    # Enter registration details
    def enter_first_name(self, first_name):
        self.first_name.fill(first_name)

    def enter_last_name(self, last_name):
        self.last_name.fill(last_name)

    def enter_email(self, email):
        self.email.fill(email)

    def enter_password(self, password):
        self.password.fill(password)

    def enter_confirm_password(self, confirm_password):
        self.confirm_password.fill(confirm_password)

    # Submit registration
    def click_register(self):
        self.register_button.click()

    # Page and registration checks
    def is_register_page_displayed(self):
        return self.register_heading.is_visible()

    def is_register_successed(self):
        return self.registration_success_message.filter(
            has_text="Your registration completed"
        ).is_visible()

    # Validation checks
    def are_required_field_errors_displayed(self):
        return (
            self.first_name_error.is_visible()
            and self.last_name_error.is_visible()
            and self.email_error.is_visible()
            and self.password_error.is_visible()
            and self.confirm_password_error.is_visible()
        )

    def is_password_mismatch_error_displayed(self):
        return self.confirm_password_error.is_visible()

    def is_invalid_email_error_displayed(self):
        return self.email_error.is_visible()

    def is_existing_email_error_displayed(self):
        return self.register_existing_user.is_visible()

    def is_password_length_error_displayed(self):
        return self.password_error.is_visible()
