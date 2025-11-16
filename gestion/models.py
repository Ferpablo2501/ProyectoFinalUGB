# gestion/models.py

from django.db import models
from django.contrib.auth.models import User # Necesario para la relación con docente

# [cite_start]Requisito: Modelo Curso [cite: 23]
class Curso(models.Model):
    # [cite_start]Requisito: nombre (máx. 100, mín. 3) [cite: 29]
    nombre = models.CharField(max_length=100) 
    
    # [cite_start]Requisito: descripcion (texto opcional) [cite: 31]
    descripcion = models.TextField(blank=True, null=True) 
    
    # [cite_start]Requisito: docente (Foreign Key a User) [cite: 32, 33]
    docente = models.ForeignKey(User, on_delete=models.CASCADE) 

    # [cite_start]Requisito: __str__ para representación clara [cite: 42, 43]
    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name_plural = "Cursos"
        ordering = ['nombre'] # Ordenar por nombre

# [cite_start]Requisito: Modelo Estudiante [cite: 34]
class Estudiante(models.Model):
    # [cite_start]Requisito: nombre (máx. 100) [cite: 35]
    nombre = models.CharField(max_length=100) 
    # [cite_start]Requisito: edad (entero positivo entre 15 y 80 años) [cite: 36, 86]
    edad = models.IntegerField() 
    # [cite_start]Requisito: email (único) [cite: 37, 87]
    email = models.EmailField(unique=True) 
    
    # [cite_start]Requisito: __str__ para representación clara [cite: 42, 43]
    def __str__(self):
        return f"{self.nombre} ({self.email})"

    class Meta:
        verbose_name_plural = "Estudiantes"
        ordering = ['nombre']

# [cite_start]Requisito: Modelo Inscripcion [cite: 38]
class Inscripcion(models.Model):
    # [cite_start]Requisito: estudiante (Foreign Key a Estudiante) [cite: 39]
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    # [cite_start]Requisito: curso (Foreign Key a Curso) [cite: 40]
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    # [cite_start]Requisito: fecha (fecha automática de registro) [cite: 41]
    fecha = models.DateTimeField(auto_now_add=True) 

    # [cite_start]Requisito: __str__ para representación clara [cite: 42, 43]
    def __str__(self):
        return f"Inscripción de {self.estudiante.nombre} en {self.curso.nombre}"

    class Meta:
        verbose_name_plural = "Inscripciones"
        ordering = ['-fecha'] # Ordenar por fecha de registro descendente
        # Restricción: No permitir que un estudiante se inscriba dos veces en el mismo curso
        unique_together = ('estudiante', 'curso')