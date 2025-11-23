from django.urls import path
from . import views

urlpatterns = [
    # 1. Autenticación y Home
    path('', views.home_view, name='home'),
    
    # 2. Rutas para Cursos (CRUD)
    path('cursos/', views.curso_list_view, name='cursos_lista'),
    path('cursos/nuevo/', views.curso_create_view, name='cursos_nuevo'),
    path('cursos/editar/<int:pk>/', views.curso_update_view, name='cursos_editar'),
    path('cursos/eliminar/<int:pk>/', views.curso_delete_view, name='cursos_eliminar'),
    
    # 3. Rutas para Estudiantes (CRUD)
    path('estudiantes/', views.estudiante_list_view, name='estudiantes_lista'),
    path('estudiantes/nuevo/', views.estudiante_create_view, name='estudiantes_nuevo'),
    path('estudiantes/editar/<int:pk>/', views.estudiante_update_view, name='estudiantes_editar'),
    path('estudiantes/eliminar/<int:pk>/', views.estudiante_delete_view, name='estudiantes_eliminar'),
    
    # 4. Rutas para Inscripciones (CRUD COMPLETO)
    path('inscripciones/', views.inscripcion_list_view, name='inscripciones_lista'),
    path('inscripciones/editar/<int:pk>/', views.inscripcion_update_view, name='inscripciones_editar'), # AÑADIDO
    path('inscripciones/eliminar/<int:pk>/', views.inscripcion_delete_view, name='inscripciones_eliminar'), # AÑADIDO
]