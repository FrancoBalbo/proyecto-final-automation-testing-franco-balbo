# Proyecto Final - Automation Testing

Framework de pruebas automatizadas de Franco Balbo. Valida el flujo de compra de
SauceDemo y el contrato HTTP de la API publica JSONPlaceholder con Python, Pytest,
Selenium WebDriver, Requests y pytest-html. Git y GitHub registran la evolucion
desde la preentrega.

## Estructura

| Ruta | Contenido |
| --- | --- |
| `pages/` | Page Objects de login, catalogo, carrito y las tres pantallas de checkout. |
| `data/saucedemo.json` | Datos demo de acceso, producto y checkout. |
| `tests/ui/` | Pruebas Selenium. Cada ejecucion inicia un navegador independiente. |
| `tests/api/` | Pruebas HTTP independientes con Requests. |
| `conftest.py` | Fixture de navegador, modo headless y capturas ante fallos. |
| `pytest.ini` | Marcadores, reporte HTML y configuracion del log. |
| `reports/` | Artefactos generados localmente por Pytest. |

## Cobertura

| ID | Escenario | Resultado esperado |
| --- | --- | --- |
| UI-01 | Login valido | Se abre el inventario y se muestra Products. |
| UI-02 | Login rechazado (2 datos) | Credenciales invalidas o usuario bloqueado muestran el mensaje correspondiente. |
| UI-03 | Catalogo | Lista con productos, nombre, precio, menu y selector de orden. |
| UI-04 | Agregar producto al carrito | El contador indica un producto y el carrito contiene la mochila seleccionada. |
| UI-05 | Checkout | Se completa el formulario, se verifica el resumen y se confirma la orden. |
| API-01 | GET /posts/1 | 200 con el ID, autor, titulo y cuerpo esperados. |
| API-02 | POST /posts | 201 con un ID generado y los datos enviados. |
| API-03 | DELETE /posts/1 | 200 con un objeto JSON vacio. |
| API-04 | GET /posts/999999 | 404 con un objeto JSON vacio. |

La suite contiene 5 escenarios UI (6 ejecuciones al parametrizar UI-02) y
4 casos API. JSONPlaceholder simula POST y DELETE sin persistir los cambios.

## Instalacion

Requisitos: Python 3.12, Google Chrome y acceso a SauceDemo y JSONPlaceholder.
Selenium Manager resuelve el controlador de Chrome. Para usar una instalacion
especifica se pueden definir las variables `CHROME_BINARY` y `CHROMEDRIVER`.

Desde la raiz del repositorio en Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Ejecucion

```bash
python -m pytest -v
python -m pytest -v --headless
python -m pytest -v -m ui
python -m pytest -v -m api
```

En PowerShell, si se sigue la instalacion anterior, reemplazar `python` por
`\.venv\Scripts\python.exe`. La suite API se ejecuta sin abrir Chrome.

## Reporte y diagnostico

Abrir `reports/report.html` en el navegador. El resumen muestra cuantos casos
pasaron o fallaron y la tabla muestra el resultado y la duracion individual.
Al expandir un fallo se ve el detalle de la asercion o excepcion y, en pruebas
UI con el navegador disponible, una captura integrada al HTML. La misma imagen
queda en `reports/screenshots/` con el nombre de la prueba y la fecha y hora.

Consultar `reports/execution.log` para ver las acciones del navegador y los
metodos, rutas y codigos HTTP registrados por las pruebas API. Cada ejecucion
regenera el reporte HTML y el log.
