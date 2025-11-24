from django.urls import path
from . import views
from usuarios import views as admin_views  # Alias para evitar conflictos con otras vistas

app_name = 'usuarios'

urlpatterns = [

    # ---------------------------
    # Autenticación
    # ---------------------------
    path('', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('home/', views.home, name='home'),
    path('logout/', views.logout_view, name='logout'),

    # ---------------------------
    # Panel de Administración
    # ---------------------------
    path('panel/', views.panel_admin, name='panel_admin'),

    # ---------------------------
    # CRUD Usuarios
    # ---------------------------
    path('panel/usuarios/', views.usuarios_list, name='usuarios_list'),
    path('panel/usuarios/crear/', views.usuario_create, name='usuario_create'),
    path('panel/usuarios/editar/<int:id>/', views.usuario_edit, name='usuario_edit'),
    path('panel/usuarios/eliminar/<int:id>/', views.usuario_delete, name='usuario_delete'),

    # ---------------------------
    # CRUD Reservas (Admin)
    # ---------------------------
    path('panel/reservas/', admin_views.admin_reserva_list, name='admin_reserva_list'),
    path('panel/reservas/crear/', admin_views.admin_reserva_create, name='admin_reserva_create'),
    path('panel/reservas/editar/<int:reserva_id>/', admin_views.admin_reserva_edit, name='admin_reserva_edit'),
    path('panel/reservas/eliminar/<int:reserva_id>/', admin_views.admin_reserva_delete, name='admin_reserva_delete'),

    # ---------------------------
    # CRUD Canchas (Admin)
    # ---------------------------
    path('panel/canchas/', admin_views.admin_cancha_list, name='admin_cancha_list'),
    path('panel/canchas/crear/', admin_views.admin_cancha_create, name='admin_cancha_create'),
    path('panel/canchas/editar/<int:cancha_id>/', admin_views.admin_cancha_edit, name='admin_cancha_edit'),
    path('panel/canchas/eliminar/<int:cancha_id>/', admin_views.admin_cancha_delete, name='admin_cancha_delete'),

    
]
