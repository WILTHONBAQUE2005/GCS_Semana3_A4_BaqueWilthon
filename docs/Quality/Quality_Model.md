# Modelo de Calidad del Software

## Sistema básico de inventario

| Campo | Información |
|---|---|
| Documento | Modelo de calidad |
| Versión | 1.0 |
| Modelo seleccionado | ISO/IEC 25010 |
| Responsable | Baque Wilthon |

## 1. Objetivo

Definir atributos y métricas verificables para evaluar la calidad del sistema básico de inventario.

Se seleccionan seis atributos relacionados con las necesidades del caso.

## 2. Atributos y métricas

| Atributo | Definición adaptada | Métrica verificable | EC que lo soporta | Evidencia |
|---|---|---|---|---|
| Adecuación funcional | Capacidad para realizar correctamente las funciones requeridas. | El 100% de los requisitos funcionales críticos debe tener al menos una prueba asociada y aprobada. | `/docs/SRS`, `/src`, `/tests` | Matriz de trazabilidad y pruebas |
| Eficiencia de desempeño | Capacidad para responder dentro del tiempo esperado. | Al menos 19 de 20 búsquedas sobre 1000 productos deben completarse en 2 segundos o menos. | `/src`, `/tests`, `/config` | Prueba de rendimiento |
| Fiabilidad | Capacidad para mantener datos válidos durante las operaciones. | El sistema debe impedir el stock negativo en el 100% de los casos probados. | `/src`, `/tests` | Prueba de stock negativo |
| Seguridad | Protección de configuración y datos sensibles. | El repositorio debe contener 0 contraseñas, tokens o credenciales reales. | `.gitignore`, `/config`, `/src` | Revisión del repositorio |
| Mantenibilidad | Facilidad para modificar el código sin introducir errores. | Cada operación pública crítica debe tener una prueba y el 100% de la suite debe finalizar con `OK`. | `/src`, `/tests`, `CM_PLAN.md` | Resultado de `unittest` |
| Portabilidad | Facilidad para ejecutar el sistema en el entorno definido. | El sistema deberá ejecutarse con Python 3 sin instalar dependencias externas. | `/src`, `README.md`, `.gitignore` | Ejecución desde CMD |

## 3. Métricas estrella

### 3.1 Rendimiento de búsqueda

**Métrica:** al menos 19 de 20 búsquedas ejecutadas sobre un inventario de 1000 productos deben completarse en un tiempo menor o igual a 2 segundos.

**Motivo:** la búsqueda es una operación frecuente y un retraso afectaría directamente el trabajo del usuario.

**Validación:** prueba automatizada mediante `perf_counter()` y `unittest`.

### 3.2 Integridad de existencias

**Métrica:** ninguna operación deberá permitir que la existencia de un producto quede por debajo de cero.

**Motivo:** un stock negativo genera información incorrecta y decisiones equivocadas.

**Validación:** prueba automatizada que intenta registrar una salida mayor al stock disponible.

## 4. Criterio general de aceptación

La calidad de la versión se considera aceptable cuando:

1. Todas las pruebas unitarias finalizan correctamente.
2. No existen credenciales reales en el repositorio.
3. Los requisitos tienen relación con implementación y pruebas.
4. Las dos métricas estrella cuentan con evidencia.
5. El sistema puede ejecutarse siguiendo el README.