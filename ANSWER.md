
Análisis del Proyecto: Sistema de Biblioteca Django
1. Arquitectura y Relaciones
Se implementó una estructura relacional de tres niveles utilizando el ORM de Django:

Autor - Libro: Relación de uno a muchos (ForeignKey). Un autor puede tener múltiples libros registrados.

Libro - Reseña: Relación de uno a muchos. Se utilizó on_delete=models.CASCADE para que, si un libro se elimina, sus reseñas también se borren, manteniendo la integridad de la base de datos.

2. Importancia del Método __str__()
Se sobreescribió este método en todos los modelos para mejorar la experiencia de usuario en el panel de administración.

Sin él, Django mostraría etiquetas genéricas como Libro object (1).

Al implementarlo, los registros son legibles por su nombre (ej. "Cien años de soledad"), lo que facilita enormemente la gestión de datos y la depuración en la consola.

3. Implementación del Reto: Validadores
Para asegurar que la información sea de calidad, se añadieron validaciones personalizadas que actúan antes de guardar cualquier dato:

Autor: Se valida que el nombre no contenga solo espacios en blanco.

Libro: Se exige un resumen mínimo de 10 caracteres para garantizar descripciones útiles.

Reseña: Se restringe la calificación estrictamente al rango de 1 a 5, evitando errores lógicos en las puntuaciones.

4. Automatización de Datos
El script poblar_datos.py permite una carga inicial masiva. Se diseñó de forma idempotente (usando get_or_create), lo que permite ejecutarlo varias veces sin generar registros duplicados, una práctica esencial en entornos de desarrollo profesional.