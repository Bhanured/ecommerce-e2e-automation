
from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page

        # Input fields
        self.Email_login = page.locator("#Email")
        self.password_login = page.locator("#Password")

        # Checkbox
        self.Remember_me_login = page.get_by_label("Remember me?")

        # Error messages
        self.email_error_login = page.locator("span[for='Email']")
        self.incorrent_credentials_login = page.locator(
            ".validation-summary-errors"
        )

        # Buttons
        self.login_button = page.locator("input[value='Log in']")
        self.logout_button = page.get_by_text("Log out")

        # Logged-in account name
        self.account_name_login = page.locator(
            ".header-links a.account"
        )

    def open_login(self):
        self.page.goto("/login")

    def enter_email_login(self, email_id):
        self.Email_login.fill(email_id)

    def enter_password_login(self, password):
        self.password_login.fill(password)

    def is_invalid_email_error_displayed(self):
        expect(self.email_error_login).to_be_visible(timeout=5000)

    def is_credentials_error_displayed(self):
        expect(
        self.incorrent_credentials_login
    ).to_be_visible(timeout=5000)

    def click_on_Login_button(self):
        self.login_button.click()

    def get_account_name_login(self):
        expect(self.account_name_login).to_be_visible()
        return self.account_name_login.inner_text()

    def click_on_checkbox_remember_me(self):
        self.Remember_me_login.check()
