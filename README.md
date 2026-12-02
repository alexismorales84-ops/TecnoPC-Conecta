# TecnoPC Conecta — prototipo web de catálogo

**Universidad Andrés Bello — APTC106, Semana 9 (Sumativa 3)**

Este repositorio contiene el prototipo académico Django de catálogo de productos informáticos de TecnoPC Conecta. Es un incremento del proyecto web/móvil, no la solución comercial completa.

## Funcionalidades
- Usuarios autenticados y control de edición por permisos staff.
- Gestión de categorías en el administrador Django.
- Creación, búsqueda, detalle y edición de productos, con validaciones de SKU, precio y stock.
- Baja lógica mediante POST y protección CSRF; los registros se conservan con activo=False.

## Ejecutar en Windows PowerShell

Crear un entorno virtual con Python 3.13 (si python no está en PATH, utilizar la ruta del instalador):

~~~powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
~~~

Abrir http://127.0.0.1:8000/admin/ para crear una categoría y http://127.0.0.1:8000/ para acceder al catálogo.

## Verificación

~~~powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test catalogo
~~~

## Entrega Semana 9

El informe debe contener la URL pública del repositorio, mockups móviles con navegación y una propuesta detallada de integración web/móvil. El último trabajo entregado antes de esta evaluación corresponde a la Semana 6 (CRUD de TecnoPC Conecta); en la Semana 8 no se realizó un trabajo entregable. Por ello, las mejoras de esta iteración se justifican a partir de los resultados de Semana 6, sin atribuir entregables inexistentes a Semana 8. Las vistas móviles no requieren lógica de negocio todavía.

**Aviso:** publicar código en GitHub no equivale a desplegar la aplicación web en Cloud. La publicación Cloud exige configurar variables de entorno y una base de datos persistente. No subir credenciales ni la base SQLite local.
