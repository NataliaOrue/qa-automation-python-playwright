import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

# Este fixture hace el login automáticamente antes de cada test que lo pida
@pytest.fixture
def pagina_logueada(page: Page):
    login_page = LoginPage(page)
    login_page.navegar()
    login_page.iniciar_sesion("standard_user", "secret_sauce")
    return page

def test_agregar_producto_con_pom(pagina_logueada: Page):
    # Como usamos 'pagina_logueada', el test ya arranca adentro del inventario
    inventory_page = InventoryPage(pagina_logueada)

    inventory_page.agregar_mochila_al_carrito()
    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.ir_al_carrito()
    expect(pagina_logueada).to_have_url("https://www.saucedemo.com/cart.html")
