# OpenBIM Toolkit

Herramientas open source de automatización BIM para Autodesk Revit mediante Dynamo y Python.

## Descripción

OpenBIM Toolkit es una colección comunitaria de herramientas prácticas y reutilizables para automatizar flujos de trabajo BIM en Autodesk Revit. El proyecto comienza con Dynamo y Python y busca mejorar la calidad de los datos del modelo, reducir tareas repetitivas y facilitar la revisión e intercambio de información BIM.

## Módulos iniciales
- **Parameter Manager:** comprobar la existencia y los valores de parámetros.
- **Model Audit:** revisar elementos del modelo y sus propiedades.
- **Quantity Takeoff:** preparar exportaciones estructuradas de metrados.
- **Documentation:** facilitar flujos repetibles de documentación.
- **Model Utilities:** ofrecer utilidades específicas para gestionar modelos.

## Primera herramienta: Parameter Checker

El prototipo inicial se encuentra en [parameter_checker.py](src/dynamo/parameter_manager/parameter_checker.py). Comprueba una lista de elementos frente a nombres de parámetros y devuelve los estados `OK`, `EMPTY` o `MISSING`.

Es un prototipo inicial. Todavía no se ha validado en todas las combinaciones de Revit y Dynamo.

## Requisitos
- Autodesk Revit 2024, 2025 o 2026 (validación en proceso).
- Instalación compatible de Dynamo incluida con Revit.
- Nodo Python de Dynamo configurado con CPython 3.

## Inicio rápido
1. Abre un modelo de prueba en Revit, no uno de producción.
2. Inicia Dynamo y añade un nodo Python Script configurado con CPython 3.
3. Conecta los elementos Revit a `IN[0]`.
4. Conecta los nombres de parámetros como cadenas de texto a `IN[1]`.
5. Pega el contenido de `parameter_checker.py` en el nodo y ejecuta el gráfico.
6. Revisa `OUT` para consultar los resultados y el resumen.

## Documentación
- [Matriz de compatibilidad](docs/COMPATIBILITY.md)
- [Guía de Parameter Checker](src/dynamo/parameter_manager/README_ES.md)
- [Contribuir al proyecto](CONTRIBUTING.md)
- [Código de conducta](CODE_OF_CONDUCT.md)
- [Política de seguridad](SECURITY.md)
- [Historial de cambios](CHANGELOG.md)
- [Carta del proyecto](docs/PROJECT_CHARTER.md)
- [Arquitectura del proyecto](docs/ARCHITECTURE.md)
- [Estándares de desarrollo](docs/DEVELOPMENT_STANDARDS.md)
- [Estrategia de pruebas](docs/TESTING_STRATEGY.md)
- [Hoja de ruta](docs/ROADMAP.md)
- [Plantilla de especificación de módulos](docs/MODULE_TEMPLATE.md)

## Estado del proyecto

El proyecto está en su etapa inicial. Las funciones y declaraciones de compatibilidad pueden cambiar antes de una primera versión estable. No utilices scripts sin validar en entregables de producción.

## Licencia

El proyecto utiliza la licencia MIT. Consulta [LICENSE](LICENSE).
