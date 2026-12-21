from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

def test_login_exitoso_con_pom(page: Page):
    login_page = LoginPage(page)

    login_page.navegar()
    login_page.iniciar_sesion("standard_user", "secret_sauce")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
def test_login_fallido_con_pom(page: Page):
    login_page = LoginPage(page)

    login_page.navegar()
    login_page.iniciar_sesion("standard_user", "clave_mal")

    expect(login_page.error_message).to_be_visible()
