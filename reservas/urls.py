from django.urls import path
from . import views

app_name = 'reservas'

urlpatterns = [
    path('crear/<int:cancha_id>/', views.crear_reserva_front, name='crear_reserva'),
    path('', views.listar_reservas, name='listar_reservas'),
    path('<int:reserva_id>/cancelar/', views.cancelar_reserva, name='cancelar_reserva'),
    path('<int:reserva_id>/pago/', views.pago_reserva, name='pago'),
]
