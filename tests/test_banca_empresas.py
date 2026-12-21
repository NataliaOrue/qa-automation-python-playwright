import pytest
from playwright.sync_api import Page, expect
from pages.parabank_page import ParaBankPage


@pytest.mark.e2e
@pytest.mark.parametrize("monto_transferencia", [150.00])
def test_transferencia_corporativa_e2e(page: Page, monto_transferencia: float):
    banco = ParaBankPage(page)

    # 1. Login
    banco.navegar()
    banco.login("john", "demo")
    expect(page.get_by_role("heading", name="Accounts Overview")).to_be_visible()

    # 2. Setup dinámico: tomamos cuenta principal y creamos cuenta corriente destino
    cuenta_origen = page.locator("#accountTable tbody tr td a").first.inner_text().strip()
    cuenta_destino = banco.abrir_cuenta_corriente()

    # 3. Saldos iniciales
    saldo_origen_antes = banco.obtener_saldo_cuenta(cuenta_origen)
    saldo_destino_antes = banco.obtener_saldo_cuenta(cuenta_destino)

    # 4. Transferencia con validación híbrida (API HTTP 200 + UI)
    banco.realizar_transferencia(
        monto=f"{monto_transferencia:.2f}",
        cuenta_origen=cuenta_origen,
        cuenta_destino=cuenta_destino,
    )
    expect(banco.transfer_complete_heading).to_be_visible()

    # 5. Conciliación contable post-operación
    saldo_origen_despues = banco.obtener_saldo_cuenta(cuenta_origen)
    saldo_destino_despues = banco.obtener_saldo_cuenta(cuenta_destino)

    assert saldo_origen_despues == pytest.approx(saldo_origen_antes - monto_transferencia)
    assert saldo_destino_despues == pytest.approx(saldo_destino_antes + monto_transferencia)
@pytest.mark.negative
@pytest.mark.parametrize("monto_invalido", ["", "ABC", "@#$"])
def test_transferencia_rechaza_monto_invalido(page: Page, monto_invalido: str):
    banco = ParaBankPage(page)

    banco.navegar()
    banco.login("john", "demo")
    expect(page.get_by_role("heading", name="Accounts Overview")).to_be_visible()

    banco.intentar_transferencia_invalida(monto_invalido)

    # Verificamos que el sistema bloquee la operación y muestre alerta en UI
    expect(banco.transfer_complete_heading).not_to_be_visible()
        # Verificamos que el sistema bloquee la operación y muestre alerta en UI
    expect(banco.transfer_complete_heading).not_to_be_visible()
    expect(banco.amount_input).to_be_visible()
    assert "transfer" in banco.page.url

