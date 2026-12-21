# QA Automation Framework - Python, Pytest & Playwright

Suite de pruebas automatizadas End-to-End (E2E) y de API, con Page Object Model (POM), para validar flujos de e-commerce y banca.

## Proyectos cubiertos
* **SauceDemo (E-commerce):** Login, inventario, carrito y checkout.
* **ParaBank (Banca):** Transferencias entre cuentas, validación de saldos antes y después, y casos negativos.
* **JSONPlaceholder (API REST):** Validación de GET y POST de posts.

## Tecnologías utilizadas
* **Lenguaje:** Python 3
* **Framework de pruebas:** Pytest
* **Automatización Web:** Playwright (patrón Page Object Model)
* **Automatización API:** Requests

## Estructura del proyecto
* `pages/`: Clases Page Object con locators y acciones reutilizables.
    * `login_page.py` - SauceDemo
    * `parabank_page.py` - ParaBank
* `tests/`: Casos de prueba automatizados.
    * `test_login_pom.py`, `test_inventario_pom.py` - SauceDemo
    * `test_banca_empresas.py` - ParaBank
    * `test_api_posts.py` - API

## Cómo ejecutar los tests
1. Crear y activar el entorno virtual:
```bash
python -m venv venv
source venv/bin/activate