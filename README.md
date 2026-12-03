Caso 04: Cooperativa Cuenca-Guayaquil
Integrantes: Jose Sigcha, Jonnathan Jaramillo.

* Instalar dependencias: `pip install PyQt6`
* Ejecutar ejemplo guiado: `cd registro_mvc` y `python main.py`
* Ejecutar Caso 04: `cd caso_04` y `python main.py`
  
Respuestas 
¿Qué hace cada archivo: modelo.py, vista.py, controlador.py, main.py y el .ui?
modelo.py: Define las clases (Viaje, Boleto, Cooperativa), sus reglas de validación y la persistencia en archivos .txt.
vista.py: Carga la interfaz .ui, lee los datos de los inputs, actualiza las tablas (QTableWidget) y muestra alertas o errores visuales.
controlador.py: Conecta los clics de los botones con las acciones del modelo y actualiza la vista según los resultados.
main.py: Inicia QApplication, aplica el diseño de estilo.qss, instancia el modelo, la vista y el controlador, y muestra la ventana.
.ui (ventana_coperativa.ui): Archivo XML generado en Qt Designer que define la estructura visual y disposición de los widgets.

¿Por qué el modelo no importa nada de PyQt?
Porque mantiene la lógica de negocio totalmente independiente de la interfaz gráfica, permitiendo reutilizar el mismo 
modelo tanto en consola como en escritorio sin modificar sus reglas.

¿Para qué sirve el objectName y qué pasa si no coincide con el código?
Sirve como identificador único para enlazar cada componente visual del .ui con los atributos de Python; si no coincide, 
el programa lanza un AttributeError al intentar acceder al widget.

¿Qué devuelve validar() y cómo usa la vista esa información?
Devuelve una lista de tuplas (campo, mensaje) con los errores detectados; la vista usa los nombres de los campos para 
resaltar las cajas en rojo (marcar_errores) y muestra el primer mensaje en la barra de estado.

Capturas
1. Guardar con todo vacío → todos los campos en rojo.
![Descripción 1](caso_04/capturas/captura1.jpeg)

2.Celular «0812» → «debe tener 10 dígitos y empezar con 09».
![Descripción 2](caso_04/capturas/captura2.jpeg)

3. Guardar dos estudiantes → aparecen en la tabla.
![Descripción 3](caso_04/capturas/captura3.jpeg)

4. Repetir una cédula → aviso «Cédula repetida».
![Descripción 4](caso_04/capturas/captura4.jpeg)

5. Eliminar uno, cerrar y abrir → ya no está.
![Descripción 5](caso_04/capturas/captura5.jpeg)
![Descripción 6](caso_04/capturas/captura6.jpeg)

Registro
| Integrante                                 | Tareas realizadas    
| **Jose Sigcha** | `Jose001sf`              | Estructura base del Caso 04 (`Cooperativa`), archivo `main.py`, implementación del ejemplo guiado (`Registro_MVC_Ejemplo`) y ejecución de pruebas. |
| **Jonnathan Jaramillo** | `Jodaja0502`     | Programación de `controlador.py` y `vista.py` para el Caso 04, toma y subida de capturas de pantalla, y redacción del `README.md`. |
