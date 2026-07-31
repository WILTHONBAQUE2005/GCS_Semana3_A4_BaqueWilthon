# Impacto del Cambio en el Ciclo de Desarrollo

## Sistema básico de inventario

| Campo | Información |
|---|---|
| Documento | Análisis de ciclo |
| Versión | 1.0 |
| Cambio simulado | Rendimiento de búsquedas |
| Responsable | Baque Wilthon |

## 1. Cambio seleccionado

Se simula la incorporación del siguiente requisito no funcional:

> RNF-007: El sistema deberá completar al menos el 95% de las búsquedas frecuentes en un tiempo menor o igual a 2 segundos con un máximo de 1000 productos registrados.

El cambio será implementado después de crear la línea base v1.0 para demostrar que existe una diferencia verificable entre la versión aprobada y el cambio posterior.

## 2. Impacto por fase

| Fase | ¿Qué cambia? | EC afectados | Riesgo si no se controla | Evidencia de validación |
|---|---|---|---|---|
| Requisitos | Se agrega RNF-007 y su criterio de aceptación. | `SRS_v1.md` | El equipo podría interpretar de manera diferente qué significa “rápido”. | Revisión del requisito y commit |
| Análisis y diseño | Se revisa la cantidad máxima de productos y el método de búsqueda. | `Quality_Model.md`, `inventory.py` | Elegir una estructura inadecuada podría causar retrasos. | Revisión técnica |
| Implementación | Se revisa `search_products()` y se ajusta si no cumple la métrica. | `inventory.py` | El cambio podría afectar resultados existentes. | Comparación del código |
| Pruebas | Se agrega una prueba con 1000 productos y 20 búsquedas. | `test_inventory.py` | El rendimiento quedaría basado únicamente en percepción. | Captura de `unittest` |
| Despliegue | Se registra el entorno y la versión utilizada para ejecutar la prueba. | `README.md`, `config.example` | Los resultados podrían variar sin conocer el entorno. | Instrucciones de ejecución |
| Mantenimiento | Los cambios futuros deberán conservar la métrica de rendimiento. | `CHANGELOG.md`, `/tests`, tag | Una modificación posterior podría introducir una regresión. | Historial y pruebas repetibles |

## 3. Trazabilidad del cambio

| Elemento | Identificación |
|---|---|
| Requisito | RNF-007 |
| Rama prevista | `change/RNF-007-performance` |
| Archivo de requisito | `docs/SRS/SRS_v1.md` |
| Prueba prevista | `test_search_performance_rnf_007()` |
| Mensaje del commit | `test: validate RNF-007 search performance` |
| Línea base anterior | `v1.0` |

## 4. Fase más costosa

La fase más costosa para introducir este cambio sería la implementación si el requisito se descubre cuando el sistema ya contiene una gran cantidad de datos o depende de una base de datos real.

En ese momento podría ser necesario modificar estructuras de datos, consultas, índices, pruebas y configuración. Definir la métrica desde requisitos reduce el riesgo de rediseñar el sistema cuando ya se encuentra en uso.

## 5. Criterio de validación

El cambio será aceptado cuando:

1. RNF-007 esté documentado.
2. La prueba utilice 1000 productos.
3. Se ejecuten 20 búsquedas.
4. Al menos 19 búsquedas cumplan el límite de 2 segundos.
5. Todas las demás pruebas continúen aprobadas.
6. El cambio aparezca después del tag `v1.0`.