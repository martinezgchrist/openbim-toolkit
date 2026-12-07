# Linked Model Toolkit

Conjunto de rutinas para Dynamo CPython 3 orientadas a inspeccionar vínculos de Revit, extraer datos de elementos vinculados, mapear identificadores y obtener metrados geométricos básicos.

## Rutinas incluidas

| Script | Función | Salida principal |
|---|---|---|
| `linked_model_data_extractor.py` | Extrae identidad, categoría, tipo y parámetros de instancia expuestos; opcionalmente parámetros de tipo | Registros de elementos y diccionarios de parámetros |
| `linked_element_id_mapper.py` | Construye una relación entre el vínculo del anfitrión y los elementos vinculados | ID/UniqueId del vínculo, ElementId/UniqueId vinculado y clave de referencia |
| `linked_model_geometry_quantities.py` | Inspecciona sólidos, curvas de ubicación y cajas delimitadoras | Cantidad de sólidos, volumen, área superficial, longitud de curva y totales por categoría |

## Entradas de Dynamo

Todos los scripts aceptan una instancia de vínculo de Revit o una lista en `IN[0]`. Si `IN[0]` es nulo o no se conecta, el script busca todas las instancias de vínculo del documento anfitrión activo.

- Extractor de datos: `IN[1]` activa opcionalmente la extracción de parámetros de tipo (por defecto `False`).
- Geometría y metrados: `IN[1]` permite incluir geometría no visible (por defecto `False`).
- Mapeador de ID: no requiere entradas adicionales.

Utiliza un nodo Python Script configurado con CPython 3 y pega el contenido completo del script correspondiente. Las rutinas son de solo lectura.

## Cobertura de datos

El extractor recorre los parámetros expuestos mediante la API de Revit para cada elemento vinculado. Registra nombre del parámetro, ID, tipo de almacenamiento, indicador y GUID de parámetro compartido (cuando corresponda), valor, cadena de visualización y errores de lectura.

Se trata de una extracción amplia, no de una garantía de acceso a toda propiedad imaginable. Los documentos vinculados pueden no estar disponibles si el vínculo está descargado o no es accesible. Algunos valores dependen del tipo de elemento, categoría, worksharing, exposición en la API y modelo de origen. Los parámetros que referencian otros elementos devuelven ID pertenecientes al documento vinculado; deben resolverse en ese mismo documento.

## Estrategia de identificación

El ElementId de un elemento vinculado no es único globalmente en el modelo anfitrión. Por ello, el mapeador entrega:
- ElementId y UniqueId de la instancia de vínculo anfitriona.
- Nombre y ruta del documento vinculado.
- ElementId y UniqueId del elemento vinculado.
- Una clave compuesta: `UniqueId de vínculo anfitrión|UniqueId de elemento vinculado`.

Reconstruye el mapeo después de recargar o reemplazar un vínculo. No utilices únicamente el ElementId vinculado como clave entre modelos.

## Interpretación de geometría y metrados

- El volumen y el área superficial se suman a partir de los sólidos de la geometría de Revit.
- La longitud se obtiene únicamente cuando el elemento expone una `LocationCurve`.
- Las esquinas de la caja delimitadora se transforman a coordenadas del modelo anfitrión.
- Las métricas geométricas y longitudes se devuelven en unidades internas de Revit. Deben convertirse explícitamente antes de elaborar reportes.
- Son métricas geométricas sin reglas de medición específicas por disciplina. No aplican deducciones, reglas de vanos, factores de desperdicio, filtros de fase, opciones de diseño, criterios de medición ni estándares de clasificación de metrados.
- Algunas categorías y familias pueden no exponer geometría sólida, o presentar geometría simbólica o no disponible.

## Limitaciones y seguridad

- Objetivo: Revit 2024-2026 con Dynamo CPython 3; la validación de integración está pendiente.
- Ningún script modifica el modelo anfitrión ni el vinculado.
- Solo se inspeccionan documentos vinculados cargados y accesibles.
- Los modelos grandes pueden generar salidas extensas y tiempos de ejecución elevados. Comienza con una instancia de vínculo o un modelo de prueba filtrado.
- No publiques modelos de clientes, valores confidenciales, rutas de archivos ni información propietaria en incidencias públicas.
- Prueba con copias de modelos no confidenciales antes de utilizarlo en producción.

Consulta el [Registro de validación](../../../docs/VALIDATION_LOG.md) para conocer los requisitos de evidencia.
