# Plan de Gestión de Configuración

## Sistema básico de inventario

| Campo | Información |
|---|---|
| Documento | CM Plan |
| Versión | 1.0 |
| Responsable | Baque Wilthon |
| Repositorio | GCS_Semana3_A4_BaqueWilthon |

## 1. Objetivo

Definir los elementos de configuración del sistema de inventario, sus responsables y las reglas mínimas para controlar sus cambios.

## 2. Elementos de configuración

| N.º | Elemento de configuración | Ubicación | ¿Por qué es EC? | Quién lo modifica | Validación |
|---:|---|---|---|---|---|
| 1 | `README.md` | `/` | Contiene instrucciones para ejecutar, probar y reconstruir el proyecto. | Desarrollador | Revisión de instrucciones |
| 2 | `CM_PLAN.md` | `/` | Define qué elementos se controlan y cómo se gestionan los cambios. | Responsable de configuración | Revisión del plan |
| 3 | `CHANGELOG.md` | `/` | Registra las modificaciones de cada versión del sistema. | Desarrollador / responsable GCS | Comparación con commits |
| 4 | `SRS_v1.md` | `/docs/SRS/` | Define el alcance, requisitos y criterios de aceptación. | Analista / Product Owner | Revisión de requisitos |
| 5 | `Quality_Model.md` | `/docs/Quality/` | Define atributos y métricas verificables de calidad. | QA / analista de calidad | Revisión de métricas |
| 6 | `Lifecycle_Impact.md` | `/docs/Lifecycle/` | Documenta el impacto de un cambio durante el ciclo de desarrollo. | Analista / líder técnico | Revisión de impacto |
| 7 | `inventory.py` | `/src/` | Contiene la lógica principal y afecta directamente al producto. | Desarrollador | Ejecución y pruebas |
| 8 | `test_inventory.py` | `/tests/` | Comprueba requisitos y detecta errores o regresiones. | QA / desarrollador | Resultado de `unittest` |
| 9 | `config.example` | `/config/` | Define parámetros de ejecución sin guardar información sensible. | DevOps / desarrollador | Revisión del archivo |

## 3. Identificación y versionado

Los documentos utilizan una versión visible en su encabezado. El código, las pruebas y la configuración se versionan mediante commits de Git.

La versión aprobada se identifica mediante un tag anotado:

```text
v1.0

4. Convención de commits

Se utilizarán mensajes cortos y claros:

chore: estructura o configuración.
docs: documentación.
feat: funcionalidad.
test: pruebas.
fix: corrección.
5. Control de ramas
main: versión integrada y estable.
change/<identificador>: cambios posteriores a la línea base.
Todo cambio posterior a v1.0 debe indicar el requisito afectado.
Los cambios deberán fusionarse mediante Pull Request cuando sea posible.
6. Criterios para crear una línea base

La línea base podrá crearse cuando:

Los EC estén presentes en el repositorio.
Los documentos estén completos.
La aplicación pueda ejecutarse.
Todas las pruebas terminen correctamente.
No existan cambios pendientes en Git.
La versión se encuentre publicada en main.
7. Auditoría

La auditoría se realizará mediante:

Historial de commits.
Comparación de ramas.
Tag v1.0.
Release de GitHub.
Resultado de pruebas.
Matrices de trazabilidad y calidad.