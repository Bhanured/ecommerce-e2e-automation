from playwright.sync_api import Page, expect


class CatalogPage:
    def __init__(self, page: Page):
        self.page = page
        self.tags = page.locator(".tags ul li")
        self.page_title = page.locator(".page-title h1")
        self.sort_select = page.locator("#products-orderby")
        self.product_titles = page.locator(".product-title a")

    def click_on_tag(self, tag_name: str) -> None:
        tag_names = self.tags.all_inner_texts()

        for index, name in enumerate(tag_names):
            if name.strip().casefold() == tag_name.strip().casefold():
                expect(self.tags.nth(index)).to_be_visible()
                self.tags.nth(index).click()
                return

        raise ValueError(
            f"Tag '{tag_name}' was not found. Available tags: {tag_names}"
        )

    def get_tag_page_title(self) -> str:
        expect(self.page_title).to_be_visible()
        return self.page_title.inner_text().strip()

    def get_sorted_product_names(self, sort_label: str) -> list[str]:
        expect(self.sort_select).to_be_visible()
        self.sort_select.select_option(label=sort_label)
        expect(self.product_titles.first).to_be_visible()
        return self.product_titles.all_inner_texts()