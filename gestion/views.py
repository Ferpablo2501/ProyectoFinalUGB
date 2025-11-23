from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required # para proteger las vistas
from django.contrib import messages # para mostrar si es error o Ok


from .models import Curso, Estudiante, Inscripcion 
from .forms import CursoForm, EstudianteForm, InscripcionForm 

#1- Vista de Inicio 
@login_required
def home_view(request):
    return render(request, 'home.html')

# ----------------------------------------------------
# 2. GESTIÓN DE CURSOS
# ----------------------------------------------------

#2- Vista Listar Cursos (READ)
@login_required
def curso_list_view(request):
    #cursos de docente autenticado
    cursos = Curso.objects.filter(docente=request.user).order_by('nombre')
    context = {
        'cursos': cursos,
        'title': 'Listado de Cursos Asignados'
    }
    return render(request, 'cursos/lista.html', context)

#3- Para Crear Curso (CREATE)
@login_required # Añadir login_required, pues crear cursos requiere autenticación
def curso_create_view(request):
    if request.method == 'POST':
        form = CursoForm(request.POST)
        if form.is_valid():
            nuevo_curso = form.save(commit=False)
            # Asigna automáticamente el docente actual
            nuevo_curso.docente = request.user
            nuevo_curso.save()
            
            messages.success(request, f"El curso '{nuevo_curso.nombre}' ha sido creado exitosamente.")
            return redirect('cursos_lista')
        else:
            # Mensaje de error si la validación falla si no
            messages.error(request, "Error al crear el curso. Revisa el formulario, el Nombre debe tener al menos 3 caracteres.")
    else:
        form = CursoForm()

    context = {
        'form': form,
        'title': 'Crear Nuevo Curso'
    }
    return render(request, 'cursos/nuevo.html', context)

#4- Vista editar Curso (UPDATE)
@login_required
def curso_update_view(request, pk):
    # Obtiene el curso, solo el propietario pueda editar
    curso = get_object_or_404(Curso, pk=pk, docente=request.user)
    
    if request.method == 'POST':
        form = CursoForm(request.POST, instance=curso)
        if form.is_valid():
            form.save()
            messages.success(request, f"El curso '{curso.nombre}' ha sido actualizado correctamente.")
            return redirect('cursos_lista')
        else:
            messages.error(request, "Error al actualizar el curso. Revisa el formulario.")
    else:
        form = CursoForm(instance=curso)

    context = {
        'form': form,
        'title': f'Editar Curso: {curso.nombre}'
    }
    return render(request, 'cursos/nuevo.html', context) 

# 5. Vista para Eliminar Curso (DELETE)
@login_required
def curso_delete_view(request, pk):
    # Obtiene el curso, solo el propietario pueda eliminarlo
    curso = get_object_or_404(Curso, pk=pk, docente=request.user)

    if request.method == 'POST':
        curso.delete()
        messages.success(request, f"El curso '{curso.nombre}' ha sido eliminado exitosamente.")
        return redirect('cursos_lista')

    context = {
        'curso': curso,
        'title': f'Eliminar Curso: {curso.nombre}'
    }
    # La plantilla 'eliminar.html' confirmar
    return render(request, 'cursos/eliminar.html', context)

# ----------------------------------------------------
# 3. GESTIÓN DE ESTUDIANTES
# ----------------------------------------------------

@login_required
def estudiante_list_view(request):
    """Vista para listar todos los estudiantes."""
    estudiantes = Estudiante.objects.all().order_by('nombre')
    context = {
        'estudiantes': estudiantes,
        'title': 'Listado de Estudiantes Registrados'
    }
    # Esta plantilla debe estar en templates/estudiantes/lista.html
    return render(request, 'estudiantes/lista.html', context) 


@login_required
def estudiante_create_view(request):
    """Vista para crear un nuevo estudiante."""
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            # Las validaciones de edad (15-80) y email único están en EstudianteForm
            form.save()
            messages.success(request, 'El estudiante ha sido registrado exitosamente.')
            return redirect('estudiantes_lista')
        else:
            # Requisito: Mostrar mensajes de error si la validación falla
            messages.error(request, 'Error al registrar el estudiante. Revisa el formulario (Edad entre 15 y 80, Email único).')
    else:
        form = EstudianteForm()
        
    context = {
        'form': form,
        'title': 'Registrar Nuevo Estudiante'
    }
    # Esta plantilla debe estar en templates/estudiantes/nuevo.html
    return render(request, 'estudiantes/nuevo.html', context)


# Edición y Eliminación de Estudiantes
@login_required
def estudiante_update_view(request, pk):
    """Vista para editar un estudiante existente."""
    
    estudiante = get_object_or_404(Estudiante, pk=pk)
    
    if request.method == 'POST':
        form = EstudianteForm(request.POST, instance=estudiante)
        if form.is_valid():
            
            form.save()
            messages.success(request, f"El estudiante '{estudiante.nombre}' ha sido actualizado correctamente.")
            return redirect('estudiantes_lista')
        else:
            messages.error(request, "Error al actualizar el estudiante. Revisa el formulario (Edad 15-80, Email único).")
    else:
        form = EstudianteForm(instance=estudiante) # Carga los datos existentes

    context = {
        'form': form,
        'title': f'Editar Estudiante: {estudiante.nombre}'
    }
    return render(request, 'estudiantes/nuevo.html', context)


@login_required
def estudiante_delete_view(request, pk):
    """Vista para eliminar un estudiante."""
    estudiante = get_object_or_404(Estudiante, pk=pk)

    if request.method == 'POST':
        estudiante.delete()
        messages.success(request, f"El estudiante '{estudiante.nombre}' ha sido eliminado exitosamente.")
        return redirect('estudiantes_lista')

    context = {
        'estudiante': estudiante,
        'title': f'Eliminar Estudiante: {estudiante.nombre}'
    }
    return render(request, 'estudiantes/eliminar.html', context)

# ----------------------------------------------------
# 4. GESTIÓN DE INSCRIPCIONES (CRUD)
# ----------------------------------------------------

@login_required
def inscripcion_list_view(request):
    """Vista para listar inscripciones y registrar nuevas."""
    
    # 1. Manejo del Formulario (CREATE)
    if request.method == 'POST':
        form = InscripcionForm(request.POST)
        if form.is_valid():
            inscripcion = form.save(commit=False)
            # Validación: solo puede inscribir en cursos que le pertenecen
            if inscripcion.curso.docente != request.user:
                messages.error(request, f"El curso '{inscripcion.curso.nombre}' no está asignado a tu perfil y no puede ser usado para la inscripción.")
                return redirect('inscripciones_lista')
            # Si pasa la validación, guarda
            inscripcion.save()
            messages.success(request, f"Estudiante {inscripcion.estudiante.nombre} inscrito en {inscripcion.curso.nombre} exitosamente.")
            return redirect('inscripciones_lista')
        else:
            messages.error(request, "Error al registrar la inscripción. Revisa el formulario.")
    else:
        form = InscripcionForm() # 2. Inicialización 
        # Para que pueda filtrar los cursos disponibles en el formulario solo a los del docente logeado
        form.fields['curso'].queryset = Curso.objects.filter(docente=request.user)

    # 3. Listado (READ)
    inscripciones = Inscripcion.objects.filter(curso__docente=request.user).order_by('-fecha')

    context = {
        'inscripciones': inscripciones,
        'form': form,
        'title': 'Registro de Inscripciones'
    }
    return render(request, 'inscripciones/lista.html', context)


# Vista para Editar Inscripción (UPDATE)
@login_required
def inscripcion_update_view(request, pk):
    # Obtener la inscripción, asegurando que el docente sea el propietario del curso
    # Se añade la validación 'curso__docente=request.user' para que solo el docente dueño del curso pueda editar la inscripción.
    inscripcion = get_object_or_404(Inscripcion, pk=pk, curso__docente=request.user)
    
    if request.method == 'POST':
        # Instanciar el formulario con los datos POST y la instancia existente
        form = InscripcionForm(request.POST, instance=inscripcion)
        if form.is_valid():
            form.save()
            messages.success(request, f"Inscripción de '{inscripcion.estudiante.nombre}' ha sido actualizada.")
            return redirect('inscripciones_lista')
        else:
            messages.error(request, "Error al actualizar la inscripción. Revisa el formulario.")
    else:
        form = InscripcionForm(instance=inscripcion) # Cargar datos iniciales
        
    # Filtrar los cursos disponibles en el formulario solo a los del docente logeado
    form.fields['curso'].queryset = Curso.objects.filter(docente=request.user)

    context = {
        'form': form,
        'title': f'Editar Inscripción: {inscripcion}'
    }
    #  Plantilla  'inscripciones/editar.html'
    return render(request, 'inscripciones/editar.html', context)


# Vista para Eliminar Inscripción (DELETE)
@login_required
def inscripcion_delete_view(request, pk):
    # Obtener la inscripción, asegurando que el docente sea el propietario del curso
    inscripcion = get_object_or_404(Inscripcion, pk=pk, curso__docente=request.user)

    if request.method == 'POST':
        inscripcion.delete()
        messages.success(request, f"La inscripción de '{inscripcion.estudiante.nombre}' ha sido eliminada exitosamente.")
        return redirect('inscripciones_lista')

    context = {
        'inscripcion': inscripcion,
        'title': f'Eliminar Inscripción: {inscripcion.estudiante.nombre}'
    }
    
    return render(request, 'inscripciones/eliminar.html', context)