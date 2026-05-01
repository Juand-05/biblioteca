import os
import django

# Configurar el entorno de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'biblioteca_project.settings')
django.setup()

from biblioteca.models import Autor, Libro, Resena

def poblar():
    # Crear Autores
    a1 = Autor.objects.get_or_create(nombre="Gabriel García Márquez", nacionalidad="Colombiana")[0]
    a2 = Autor.objects.get_or_create(nombre="Isabel Allende", nacionalidad="Chilena")[0]

    # Crear Libros
    l1 = Libro.objects.get_or_create(
        titulo="Cien años de soledad", 
        autor=a1, 
        fecha_publicacion="1967-06-05", 
        resumen="Una joya del realismo mágico."
    )[0]

    # Crear Reseñas
    Resena.objects.get_or_create(libro=l1, texto="Increíble", calificacion=5)
    
    print("¡Base de datos poblada con éxito!")

if __name__ == '__main__':
    poblar()