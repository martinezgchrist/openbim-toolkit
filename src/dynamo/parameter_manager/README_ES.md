# Parameter Checker

**Objetivo:** auditar elementos seleccionados de Revit para comprobar la existencia y el contenido de parámetros con nombre.

## Entradas de Dynamo

| Entrada | Valor esperado | Descripción |
|---|---|---|
| IN[0] | Elemento Revit o lista | Elementos que se revisarán |
| IN[1] | Cadena o lista de cadenas | Nombres de parámetros que se revisarán |

## Salida

OUT es un diccionario que contiene:
- results: un registro por cada combinación de elemento y parámetro.
- summary: total de comprobaciones y cantidades por estado.

### Definición de estados
- OK: el parámetro existe y tiene un valor. El cero numérico es válido.
- EMPTY: el parámetro existe, pero no tiene valor o contiene una cadena vacía.
- MISSING: LookupParameter no encontró el parámetro.

## Ejecución en Dynamo
1. Abre un modelo de prueba de Revit, no uno de producción.
2. Crea un gráfico de Dynamo y añade un nodo Python Script.
3. Selecciona el motor CPython 3.
4. Conecta los elementos Revit a IN[0].
5. Conecta los nombres de parámetros a IN[1].
6. Copia el contenido de parameter_checker.py en el nodo y ejecuta el gráfico.

Los nombres de parámetros dependen del idioma de Revit y pueden no ser únicos. Este prototipo utiliza LookupParameter. Para flujos de producción se recomienda utilizar identificadores de parámetros integrados o GUID de parámetros compartidos.

## Limitaciones
- Los valores Double se devuelven en unidades internas de Revit; conviértelos antes de informar o exportar.
- El script no modifica el modelo.
- La compatibilidad Revit/Dynamo todavía no se ha validado en todas las versiones objetivo.
- Debe comprobarse la disponibilidad de ElementId.Value en la compilación exacta de la API de Revit.
- Realiza pruebas con un modelo descartable antes de utilizarlo en producción.
