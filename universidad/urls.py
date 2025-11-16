# universidad/urls.py

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    # Rutas de Autenticación de Django
    # Usa LoginView y especifica la plantilla login.html
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    # Usa LogoutView y redirige al login después de cerrar sesión
    path('logout/', LogoutView.as_view(next_page='/login/'), name='logout'),
    
    # Ruta del Panel de Administración (requerido para validar modelos)
    path('admin/', admin.site.urls),
    
    # Rutas de la Aplicación Principal 'gestion'
    # Incluye todas las rutas definidas en gestion/urls.py (home, cursos, etc.)
    path('', include('gestion.urls')),
]