# Parameter Checker

**Objetivo:** inspeccionar elementos seleccionados de Revit e informar si los parámetros indicados existen y contienen un valor.

## Entradas de Dynamo

| Entrada | Valor esperado | Descripción |
|---|---|---|
| IN[0] | Elemento Revit o lista | Elementos que se inspeccionarán |
| IN[1] | Cadena o lista de cadenas | Nombres de los parámetros que se revisarán |

Se admite un único elemento y un único nombre de parámetro. Los elementos nulos y las entradas de nombres vacías o no válidas se omiten y se contabilizan en el resumen.

## Estructura de salida

OUT es un diccionario con dos claves:

- `results`: un registro por cada combinación válida de elemento y parámetro.
- `summary`: cantidades acumuladas.

Cada registro contiene `element_id`, `parameter`, `status`, `value` y `error`. El campo `error` será nulo salvo que ocurra un fallo inesperado durante la comprobación.

### Definición de estados

| Estado | Significado |
|---|---|
| `OK` | El parámetro existe y tiene un valor. El cero numérico es válido. |
| `EMPTY` | El parámetro existe, pero no tiene valor o contiene una cadena vacía. |
| `MISSING` | `LookupParameter` no encontró el nombre solicitado. |
| `ERROR` | La comprobación generó una excepción. Revisar el campo `error` del registro. |

El resumen incluye los conteos de cada estado, los elementos omitidos y las entradas de nombres de parámetros no válidas.

## Ejecución en Dynamo

1. Abre un modelo descartable de Revit para realizar pruebas.
2. Crea un gráfico de Dynamo y añade un nodo Python Script.
3. Selecciona el motor CPython 3.
4. Conecta los elementos Revit a `IN[0]`.
5. Conecta los nombres de parámetros como cadenas de texto a `IN[1]`.
6. Copia el contenido completo de `parameter_checker.py` en el nodo.
7. Ejecuta el gráfico y revisa `OUT`, tanto los resultados individuales como el resumen.

## Interpretación y tratamiento de datos

- Los valores de tipo `Double` se devuelven en unidades internas de Revit. Deben convertirse antes de presentar o exportar metrados.
- Los valores `Integer` se devuelven como enteros; el cero es un valor válido.
- Los valores de tipo `ElementId` se devuelven como cadenas para mantener identificadores consistentes en exportaciones tabulares.
- La herramienta solo lee información del modelo; no modifica elementos ni parámetros.
- Un resultado `MISSING` indica que la búsqueda por nombre no encontró el parámetro. No demuestra que un parámetro equivalente no exista con otro nombre localizado o identificador.
- `LookupParameter` depende del nombre visible y del idioma de Revit. También puede resultar ambiguo si varios parámetros comparten el mismo nombre. Para flujos deterministas de producción, se recomienda utilizar identificadores de parámetros integrados o GUID de parámetros compartidos.

## Limitaciones y estado de validación

- Revit 2024-2026 con Dynamo CPython 3 es el rango objetivo; no constituye una afirmación de compatibilidad verificada.
- El script todavía no ha sido probado mediante integración en un entorno real de Revit/Dynamo.
- Los miembros de API como `ElementId.Value` y el respaldo `IntegerValue` deben verificarse en la compilación exacta de Revit.
- Las excepciones se capturan por cada combinación de elemento y parámetro para evitar que un fallo detenga las demás comprobaciones. Esto no sustituye las pruebas de integración.
- Realiza las pruebas en un modelo descartable antes de utilizar los resultados en entregables de producción.

## Registro de validación

Registra cada entorno real de prueba Revit/Dynamo y sus resultados observados en el [Registro de validación](../../../docs/VALIDATION_LOG.md). El estado actual de integración es pendiente de prueba.

## Solución de problemas

| Síntoma | Revisión recomendada |
|---|---|
| No se generan registros | Comprueba que IN[0] contenga elementos válidos y que IN[1] incluya cadenas no vacías. |
| Muchos resultados `MISSING` | Revisa la escritura, el idioma de Revit, la vinculación del parámetro y su disponibilidad para la categoría seleccionada. |
| Estado `ERROR` | Lee el campo `error` del registro y documenta las versiones de Revit, Dynamo y Python. |
| Los valores muestran unidades inesperadas | Recuerda que los valores `Double` están expresados en unidades internas de Revit. |
