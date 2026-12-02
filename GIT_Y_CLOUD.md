# Repositorio y despliegue Cloud — TecnoPC Conecta

## Evidencia de GitHub
- Copiar al informe la URL del repositorio público.
- Capturar la lista de archivos fuente y la pestaña **Commits** con el primer commit.
- Verificar que no se hayan subido archivos .env, db.sqlite3, credenciales ni entornos virtuales.

## Funcionamiento
- Ejecutar `python manage.py check` y `python manage.py test catalogo` en un entorno con dependencias instaladas.
- Probar manualmente creación, búsqueda, edición, baja lógica y permisos.
- El repositorio no incluye datos de prueba privados.

## Cloud
GitHub aloja el código: **no equivale** a alojar Django en Cloud.
Para Cloud se requiere un proveedor web con WSGI, HTTPS y base de datos persistente (PostgreSQL).
1. Definir `DATABASE_URL` y `DJANGO_SECRET_KEY` mediante variables de entorno privadas.
2. Definir `DJANGO_DEBUG=0`, `DJANGO_ALLOWED_HOSTS` y `DJANGO_CSRF_TRUSTED_ORIGINS`.
3. Ejecutar `pip install -r requirements.txt && python manage.py collectstatic --noinput`.
4. Ejecutar `python manage.py migrate` sobre la base persistente.
5. Iniciar con `gunicorn tecnopc.wsgi:application --bind 0.0.0.0:$PORT`.
6. Crear una cuenta administrativa por un procedimiento seguro.
7. Verificar la URL pública antes de declararlo desplegado.

## Semana 9
Crear mockups de navegación móvil y describir su integración futura con el backend.
La mejora de Semana 8 requiere documentación específica para no inventar resultados.
