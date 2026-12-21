from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        # Guardamos los elementos (locators) en un solo lugar
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_message = page.locator("[data-test='error']")

    def navegar(self):
        self.page.goto("https://saucedemo.com")

    def iniciar_sesion(self, usuario: str, clave: str):
        self.username_input.fill(usuario)
        self.password_input.fill(clave)
        self.login_button.click()
