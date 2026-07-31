# Sistema básico de inventario

Repositorio académico desarrollado para aplicar gestión de configuración de software, identificación de elementos de configuración, trazabilidad, calidad y análisis del ciclo de desarrollo.

## Caso elegido

Se seleccionó un sistema de inventario porque posee un flujo claro: registrar productos, actualizar existencias, realizar búsquedas y generar un reporte de stock bajo.

## Objetivo

Construir un paquete mínimo, auditable y trazable que contenga requisitos, código, pruebas, configuración, métricas de calidad y análisis del impacto de cambios.

## Funciones principales

- Registrar productos.
- Evitar códigos duplicados.
- Actualizar existencias.
- Impedir stock negativo.
- Buscar por código o nombre.
- Generar un reporte de stock bajo.

## Estructura

```text
GCS_Semana3_A4_BaqueWilthon
│
├── config
│   └── config.example
├── docs
│   ├── Lifecycle
│   │   └── Lifecycle_Impact.md
│   ├── Quality
│   │   └── Quality_Model.md
│   └── SRS
│       └── SRS_v1.md
├── src
│   └── inventory.py
├── tests
│   └── test_inventory.py
├── .gitignore
├── CHANGELOG.md
├── CM_PLAN.md
└── README.md
```

## Elementos de configuración

Los elementos controlados se encuentran definidos en `CM_PLAN.md`. Incluyen documentación, código, pruebas, configuración y registro de cambios.

## Requisitos

- Git.
- Python 3.
- CMD o terminal compatible.

No se requieren dependencias externas.

## Ejecutar la aplicación

Desde la carpeta principal:

```cmd
python src\inventory.py
```

## Ejecutar las pruebas

```cmd
python -m unittest discover -s tests -p "test_*.py"
```

El resultado esperado debe finalizar con:

```text
OK
```

## Modelo de calidad

El proyecto utiliza seis atributos basados en ISO/IEC 25010:

1. Adecuación funcional.
2. Eficiencia de desempeño.
3. Fiabilidad.
4. Seguridad.
5. Mantenibilidad.
6. Portabilidad.

Las métricas verificables están documentadas en:

```text
docs/Quality/Quality_Model.md
```

## Crear la línea base

Antes de crear `v1.0`:

```cmd
git checkout main
git status
python src\inventory.py
python -m unittest discover -s tests -p "test_*.py"
```

Crear y publicar la línea base:

```cmd
git tag -a v1.0 -m "Baseline v1.0: EC + Quality Model + Lifecycle Impact"
git push origin v1.0
```

## Verificar la línea base

```cmd
git show v1.0
git log --oneline --decorate --graph --all
```

## Control de cambios

Los cambios posteriores deben realizarse en una rama independiente:

```cmd
git checkout -b change/RNF-007-performance
```

El cambio deberá modificar el requisito, agregar evidencia de prueba y quedar registrado en el CHANGELOG.

## Autor

Baque Wilthon