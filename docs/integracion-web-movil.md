# Propuesta de integración web/móvil — Semana 9

## Estado actual verificable
- **Backend web Django:** módulo de catálogo de productos con categorías, operaciones CRUD, usuarios y baja lógica.
- **Persistencia local:** SQLite. El repositorio incluye migraciones, código y pruebas. El funcionamiento de la versión publicada debe comprobarse ejecutando las pruebas.
- **Mockup móvil navegable:** `mockups/index.html`. Las pantallas son Inicio, Catálogo, Detalle, Cotización y Mis cotizaciones. Sus datos son ilustrativos y no se guardan.
- **API REST:** aún no implementada.
- **Cloud:** el repositorio GitHub aloja archivos fuente; el despliegue de la aplicación web en una URL pública está pendiente.

## Arquitectura propuesta para próximas iteraciones

```text
Interfaz web de administración        Aplicación móvil de clientes
(Django, módulo actual)               (mockups, sin lógica actual)
             |                                      |
             +-------------> API REST <-------------+
                              (futura)
                                 |
                            Django / servicios
                                 |
                            Base de datos
                       (SQLite local en prototipo;
                       PostgreSQL a evaluar en Cloud)
```

## Módulos y servicios proyectados

| Necesidad móvil | Servicio futuro (solo diseño) | Relación con sistema web |
| --- | --- | --- |
| Consultar catálogo | `GET /api/productos/` | Lee productos activos gestionados en el panel Django |
| Consultar ficha | `GET /api/productos/{id}/` | Lee descripción, precio y disponibilidad |
| Elaborar cotización | `POST /api/cotizaciones/` | Crea una solicitud asociada a un usuario y productos |
| Consultar seguimiento | `GET /api/cotizaciones/mis/` | Obtiene el estado informado por el módulo administrativo |
| Inicio de sesión de cliente | Autenticación futura (a definir) | Protección de datos personales y cotizaciones |

**Las rutas `/api/...` son propuestas; actualmente NO existen.** Las rutas reales del prototipo web son `/`, `/producto/nuevo/`, `/producto/<int:pk>/`, `/producto/<int:pk>/editar/` y `/producto/<int:pk>/eliminar/`.

## Secuencia de navegación móvil diseñada
1. Inicio: accesos a búsqueda, catálogo y cotizaciones.
2. Catálogo: productos y campo de búsqueda (datos de muestra).
3. Detalle: ficha, precio y botón «Agregar a cotización».
4. Cotización: resumen estimado y simulación de envío.
5. Mis cotizaciones: estados ilustrativos de seguimiento.

## Decisiones y justificación
- **Separar interfaces:** el panel web responde a las necesidades administrativas y la móvil a la consulta del cliente.
- **Reutilizar lógica y datos:** la API REST futura evita mantener catálogos contradictorios entre plataformas.
- **Usar un CRUD mínimo:** permite validar integridad, SKU, stock, edición y baja lógica antes de extender el alcance.
- **No simular integración existente:** las capturas evidencian navegación, no transacciones reales ni conexión Cloud.
- **Seguridad futura:** autenticar clientes, definir permisos por operación, proteger datos, exigir HTTPS y registrar cambios.
- **Persistencia Cloud:** evaluar PostgreSQL y migraciones para evitar pérdida de datos en discos efímeros.

## Relación con el proyecto
Conserva la continuidad de TecnoPC Conecta: propuesta de solución en Semana 3, primera implementación funcional de productos entregada en Semana 6 y diseño de navegación móvil en Semana 9. El estudiante indicó que no se realizó trabajo entregable en Semana 8; por tanto, no se atribuyen resultados ni mejoras a un informe de esa semana. Las mejoras nuevas se sustentan en la implementación y pruebas de Semana 6.

## Evidencias recomendadas
- URL del repositorio GitHub y primer commit.
- Captura del CRUD funcionando y pruebas documentadas.
- Cinco pantallas del mockup navegable.
- Arquitectura conceptual de web, API y móvil, identificando servicios pendientes.
