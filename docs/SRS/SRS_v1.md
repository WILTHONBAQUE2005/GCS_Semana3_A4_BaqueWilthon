# Especificación de Requisitos de Software

## Sistema básico de inventario

| Campo | Información |
|---|---|
| Documento | SRS |
| Versión | 1.0 |
| Estado | Modificado después de la línea base v1.0 |
| Autor | Baque Wilthon |
| Caso | Sistema de inventario |

## 1. Objetivo

Definir los requisitos funcionales y no funcionales de un sistema básico para registrar productos, controlar existencias, realizar búsquedas y generar un reporte de stock bajo.

## 2. Alcance

El sistema permitirá registrar productos mediante un código único, actualizar sus existencias, buscarlos por código o nombre y consultar cuáles tienen una cantidad igual o menor al límite mínimo configurado.

La versión inicial funcionará en memoria y no utilizará base de datos, interfaz gráfica ni autenticación.

## 3. Flujo principal

1. El usuario registra un producto.
2. El sistema valida sus datos.
3. El usuario registra una entrada o salida de existencias.
4. El usuario busca un producto.
5. El sistema genera un reporte de stock bajo.

## 4. Requisitos funcionales

| ID | Requisito | Descripción | Criterio de aceptación |
|---|---|---|---|
| REQ-001 | Registrar producto | El sistema deberá registrar un producto con código, nombre, cantidad y precio. | El producto queda disponible para consulta con todos sus datos. |
| REQ-002 | Actualizar existencias | El sistema deberá permitir aumentar o disminuir la cantidad disponible. | La nueva cantidad corresponde a la cantidad anterior más el movimiento realizado. |
| REQ-003 | Buscar productos | El sistema deberá buscar productos mediante su código o nombre. | La búsqueda devuelve los productos que coinciden con el texto ingresado. |
| REQ-004 | Reportar stock bajo | El sistema deberá mostrar los productos cuya existencia sea igual o menor al límite configurado. | El reporte contiene únicamente los productos con stock bajo. |
| REQ-005 | Evitar códigos duplicados | El sistema deberá impedir el registro de dos productos con el mismo código. | El segundo registro es rechazado y el producto original se mantiene. |

## 5. Requisito no funcional

| ID | Requisito | Descripción | Criterio de aceptación |
|---|---|---|---|
| REQ-006 | Mantenibilidad y configuración segura | El código deberá estar dividido en funciones y la configuración no deberá incluir contraseñas ni datos sensibles. | Las operaciones tienen pruebas y el repositorio solo contiene `config.example`. |
| RNF-007 | Rendimiento de búsqueda | El sistema deberá completar al menos el 95% de las búsquedas en 2 segundos o menos con un máximo de 1000 productos. | Al menos 19 de 20 búsquedas cumplen el límite establecido. |

## 6. Restricciones

- El sistema utilizará Python 3.
- La información permanecerá en memoria.
- No se incluirán contraseñas, tokens ni credenciales reales.
- El sistema utilizará solamente módulos de la biblioteca estándar de Python.
- Los cambios serán controlados mediante Git.

## 7. Matriz de trazabilidad

| Requisito | Implementación | Evidencia de prueba |
|---|---|---|
| REQ-001 | `register_product()` | `test_register_product()` |
| REQ-002 | `update_stock()` | `test_update_stock()` |
| REQ-003 | `search_products()` | `test_search_products()` |
| REQ-004 | `low_stock_report()` | `test_low_stock_report()` |
| REQ-005 | `register_product()` | `test_reject_duplicate_code()` |
| REQ-006 | Código, pruebas y configuración | Revisión del repositorio |
| RNF-007 | `search_products()` | `test_search_performance_rnf_007()` |

## 8. Aprobación

Los requisitos REQ-001 a REQ-006 pertenecen a la línea base v1.0. El requisito RNF-007 fue agregado posteriormente mediante un cambio controlado.