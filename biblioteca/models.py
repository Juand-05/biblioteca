from django.db import models
from django.core.exceptions import ValidationError

# --- Validadores Personalizados ---
def validar_nombre(value):
    if not value.strip():
        raise ValidationError("El nombre no puede estar vacío.")

def validar_resumen(value):
    if len(value) < 10:
        raise ValidationError("El resumen debe tener al menos 10 caracteres.")

def validar_nota(value):
    if value < 1 or value > 5:
        raise ValidationError("La calificación debe estar entre 1 y 5.")

# --- Modelos ---
class Autor(models.Model):
    nombre = models.CharField(max_length=100, validators=[validar_nombre])
    nacionalidad = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Libro(models.Model):
    titulo = models.CharField(max_length=100)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='libros')
    fecha_publicacion = models.DateField()
    resumen = models.TextField(validators=[validar_resumen])

    def __str__(self):
        return self.titulo

class Resena(models.Model):
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, related_name='resenas')
    texto = models.TextField()
    calificacion = models.IntegerField(validators=[validar_nota])
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.libro.titulo} - {self.calificacion}/5"