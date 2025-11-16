from django import forms
from .models import Curso, Estudiante, Inscripcion
from django.core.exceptions import ValidationError

# 1. Formulario para Cursos (Módulo 1)

class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = ['nombre', 'descripcion']
        labels = {
            'nombre': 'Nombre del Curso',
            'descripcion': 'Descripción'
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        if len(nombre) < 3:
            raise ValidationError("El nombre del curso debe tener al menos 3 caracteres.")
        return nombre


# 2. Formulario para Estudiantes (Módulo 2)

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'edad', 'email']
        labels = {
            'nombre': 'Nombre Completo',
            'edad': 'Edad (entre 15 y 80)',
            'email': 'Correo Electrónico Único'
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'edad': forms.NumberInput(attrs={'class': 'form-control', 'min': 15, 'max': 80}), 
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

    def clean_edad(self):
        edad = self.cleaned_data.get('edad')
        if not (15 <= edad <= 80):
            raise ValidationError("La edad debe ser un entero positivo entre 15 y 80 años.")
        return edad


# 2. Formulario para Inscripciones (Nuevo)

class InscripcionForm(forms.ModelForm):
    # Opcional: Filtramos los cursos para mostrar solo los del docente autenticado
    # Esto es más complejo en un form de ModelForm sin override en la vista, así que 
    # por simplicidad usaremos la forma base, asumiendo que el docente solo necesita ver sus cursos.
    
    class Meta:
        model = Inscripcion
        fields = ['estudiante', 'curso']
        labels = {
            'estudiante': 'Seleccione Estudiante',
            'curso': 'Seleccione Curso (Solo se muestran cursos registrados)',
        }
        widgets = {
            'estudiante': forms.Select(attrs={'class': 'form-select'}),
            'curso': forms.Select(attrs={'class': 'form-select'}),
        }