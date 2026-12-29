from playwright.sync_api import Page

class ParaBankPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://parabank.parasoft.com/parabank/index.htm"

        # Login
        self.username_input = page.locator('input[name="username"]')
        self.password_input = page.locator('input[name="password"]')
        self.login_button = page.locator('input[type="submit"][value="Log In"]')

        # Menú lateral
        self.open_account_link = page.get_by_role("link", name="Open New Account")
        self.accounts_overview_link = page.get_by_role("link", name="Accounts Overview")
        self.transfer_funds_link = page.get_by_role("link", name="Transfer Funds")

        # Open New Account
        self.account_type_select = page.locator("#type")
        self.open_account_button = page.locator('input[type="button"][value="Open New Account"]')
        self.new_account_id_link = page.locator("#newAccountId")

        # Transfer Funds
        self.amount_input = page.locator("#amount")
        self.from_account_select = page.locator("#fromAccountId")
        self.to_account_select = page.locator("#toAccountId")
        self.transfer_button = page.locator('input[type="submit"][value="Transfer"]')
        self.transfer_complete_heading = page.get_by_role("heading", name="Transfer Complete!")

        # Mensajes de error en Transfer Funds - por CSS, más estable
        self.transfer_error_heading = page.locator("h1.title", has_text="Error")
        self.internal_error_message = page.locator("p.error", has_text="An internal error has occurred and has been logged.")

    def navegar(self):
        self.page.goto(self.url)

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def abrir_cuenta_corriente(self) -> str:
        """Crea una cuenta CHECKING nueva y devuelve su ID."""
        self.open_account_link.click()
        self.account_type_select.select_option("CHECKING")
        self.from_account_select.locator("option").first.wait_for(state="attached")
        self.open_account_button.click()
        self.new_account_id_link.wait_for(state="visible")
        return self.new_account_id_link.inner_text().strip()

    def obtener_saldo_cuenta(self, account_id: str) -> float:
        """Consulta el saldo numérico de una cuenta en Accounts Overview."""
        self.accounts_overview_link.click()
        fila = self.page.locator("#accountTable tbody tr", has_text=account_id)
        fila.wait_for(state="visible")
        texto_saldo = fila.locator("td").nth(1).inner_text().strip()
        return float(texto_saldo.replace("$", "").replace(",", ""))

    def realizar_transferencia(self, monto: str, cuenta_origen: str, cuenta_destino: str):
        """Ejecuta transferencia y valida que el backend responda HTTP 200."""
        self.transfer_funds_link.click()
        self.from_account_select.locator("option").first.wait_for(state="attached")
        self.from_account_select.select_option(cuenta_origen)
        self.to_account_select.select_option(cuenta_destino)
        self.amount_input.fill(monto)

        with self.page.expect_response(
            lambda res: "/services_proxy/bank/transfer" in res.url and res.status == 200
        ):
            self.transfer_button.click()

    def intentar_transferencia_invalida(self, monto: str):
        """Intenta enviar una transferencia con datos inválidos para probar validaciones."""
        self.transfer_funds_link.click()
        self.from_account_select.locator("option").first.wait_for(state="attached")
        self.amount_input.fill(monto)
        self.transfer_button.click()