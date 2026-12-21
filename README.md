# QA Automation Framework - Python, Pytest & Playwright

Proyecto de automatización de pruebas End-to-End (UI) y API REST desarrollado con Python.

## Tecnologías utilizadas
* **Lenguaje:** Python 3
* **Framework de pruebas:** Pytest
* **Automatización Web:** Playwright (patrón Page Object Model)
* **Automatización API:** Requests

## Estructura del proyecto
* `pages/`: Clases Page Object con locators y acciones reutilizables.
* `tests/`: Casos de prueba automatizados de UI (`test_login_pom.py`, `test_inventario_pom.py`) y API (`test_api_posts.py`).

## Cómo ejecutar las pruebas
1. Clonar el repositorio e instalar dependencias:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```
2. Ejecutar toda la suite de pruebas:
   ```bash
   python -m pytest -v
   ```
