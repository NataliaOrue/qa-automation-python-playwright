from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        # Elementos de la pantalla de productos
        self.add_backpack_button = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")
        self.cart_link = page.locator("[data-test='shopping-cart-link']")

    def agregar_mochila_al_carrito(self):
        self.add_backpack_button.click()

    def ir_al_carrito(self):
        self.cart_link.click()
