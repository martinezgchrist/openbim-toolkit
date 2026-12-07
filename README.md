# OpenBIM Toolkit

Open-source BIM automation tools for Autodesk Revit using Dynamo and Python.

[English](#english) | [Español](#español)

## English

OpenBIM Toolkit is a community-driven collection of practical, reusable automation tools for BIM workflows in Autodesk Revit. It starts with Dynamo and Python and aims to improve model data quality, reduce repetitive work, and make BIM information easier to inspect and exchange.

### Initial modules
- **Parameter Manager:** inspect parameter presence and values.
- **Model Audit:** review model elements and selected properties.
- **Quantity Takeoff:** prepare structured quantity exports.
- **Documentation:** support repeatable documentation workflows.
- **Model Utilities:** provide focused model-management helpers.

### Linked Model Toolkit

A new Dynamo routine set is available for linked-model parameter extraction, identifier mapping, and geometry-derived quantities. See the [English guide](src/dynamo/link_model_toolkit/README.md) and [guía en español](src/dynamo/link_model_toolkit/README_ES.md). These routines are read-only prototypes; Revit/Dynamo integration validation is pending.

### First tool: Parameter Checker

The first prototype is located at [parameter_checker.py](src/dynamo/parameter_manager/parameter_checker.py). It checks selected elements against parameter names and reports `OK`, `EMPTY`, or `MISSING`.

This is an early prototype and has not yet been validated in every Revit/Dynamo combination. Review the [compatibility matrix](docs/COMPATIBILITY.md) and module guide before production use.

### Requirements
- Autodesk Revit 2024, 2025, or 2026 (validation in progress).
- Compatible Dynamo installation bundled with Revit.
- Dynamo Python node using CPython 3.

### Quick start
1. Open a non-production test model in Revit.
2. Launch Dynamo and add a Python Script node configured for CPython 3.
3. Connect Revit elements to `IN[0]`.
4. Connect parameter names as strings to `IN[1]`.
5. Paste the script and run the graph.
6. Inspect `OUT` for individual results and summary counts.

Start with a disposable test model. Do not run unvalidated scripts on production deliverables.

### Documentation
- [Compatibility matrix](docs/COMPATIBILITY.md)
- [Parameter Checker guide (English)](src/dynamo/parameter_manager/README.md)
- [Guía de Parameter Checker (español)](src/dynamo/parameter_manager/README_ES.md)
- [Contributing](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Security policy](SECURITY.md)
- [Changelog](CHANGELOG.md)
- [Project charter](docs/PROJECT_CHARTER.md)
- [Architecture overview](docs/ARCHITECTURE.md)
- [Development standards](docs/DEVELOPMENT_STANDARDS.md)
- [Testing strategy](docs/TESTING_STRATEGY.md)
- [Validation log](docs/VALIDATION_LOG.md)
- [Project roadmap](docs/ROADMAP.md)
- [Module specification template](docs/MODULE_TEMPLATE.md)

## Español

OpenBIM Toolkit es una colección comunitaria de herramientas de automatización BIM prácticas y reutilizables para Autodesk Revit. Comienza con Dynamo y Python y busca mejorar la calidad de los datos del modelo, reducir tareas repetitivas y facilitar la revisión e intercambio de información BIM.

### Módulos iniciales
- **Parameter Manager:** comprobar la existencia y los valores de parámetros.
- **Model Audit:** revisar elementos del modelo y sus propiedades.
- **Quantity Takeoff:** preparar exportaciones estructuradas de metrados.
- **Documentation:** facilitar flujos repetibles de documentación.
- **Model Utilities:** ofrecer utilidades específicas para gestionar modelos.

### Linked Model Toolkit

Se incorpora un conjunto de rutinas Dynamo para extraer parámetros de modelos vinculados, mapear identificadores y obtener métricas geométricas. Consulta la [guía en inglés](src/dynamo/link_model_toolkit/README.md) y la [guía en español](src/dynamo/link_model_toolkit/README_ES.md). Son prototipos de solo lectura; la validación Revit/Dynamo está pendiente.

### Primera herramienta: Parameter Checker

El primer prototipo se encuentra en [parameter_checker.py](src/dynamo/parameter_manager/parameter_checker.py). Comprueba una lista de elementos frente a nombres de parámetros y devuelve los estados `OK`, `EMPTY` o `MISSING`.

Es un prototipo inicial. Todavía no se ha validado en todas las combinaciones de Revit y Dynamo. Consulta la [matriz de compatibilidad](docs/COMPATIBILITY.md) y la guía del módulo antes de utilizarlo en modelos de producción.

### Requisitos
- Autodesk Revit 2024, 2025 o 2026 (validación en proceso).
- Instalación compatible de Dynamo incluida con Revit.
- Nodo Python de Dynamo configurado con CPython 3.

### Inicio rápido
1. Abre un modelo de prueba en Revit, no uno de producción.
2. Inicia Dynamo y añade un nodo Python Script configurado con CPython 3.
3. Conecta los elementos Revit a `IN[0]`.
4. Conecta los nombres de parámetros como cadenas de texto a `IN[1]`.
5. Pega el script y ejecuta el gráfico.
6. Revisa `OUT` para consultar los resultados y el resumen.

Comienza con un modelo descartable. No ejecutes scripts sin validar en entregables de producción.

### Documentación
- [Matriz de compatibilidad](docs/COMPATIBILITY.md)
- [Guía de Parameter Checker (inglés)](src/dynamo/parameter_manager/README.md)
- [Guía de Parameter Checker (español)](src/dynamo/parameter_manager/README_ES.md)
- [Cómo contribuir](CONTRIBUTING.md)
- [Código de conducta](CODE_OF_CONDUCT.md)
- [Política de seguridad](SECURITY.md)
- [Historial de cambios](CHANGELOG.md)

## License / Licencia

This project is licensed under the MIT License. See [LICENSE](LICENSE).
