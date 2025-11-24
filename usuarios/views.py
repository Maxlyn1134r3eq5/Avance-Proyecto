from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Usuario
from reservas.models import Reserva
from canchas.models import Cancha
from usuarios.form import UsuarioForm
from canchas.form import CanchaForm


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        correo = request.POST.get('correo', '').strip()
        password = request.POST['password']

        if not correo:
            messages.error(request, 'El correo es obligatorio.')
            return redirect('usuarios:register')

        if Usuario.objects.filter(correo=correo).exists():
            messages.error(request, 'El correo ya está registrado.')
            return redirect('usuarios:register')

        if Usuario.objects.filter(username=username).exists():
            messages.error(request, 'Ese nombre de usuario ya existe.')
            return redirect('usuarios:register')

        usuario = Usuario.objects.create_user(
            username=username,
            correo=correo,
            email=correo,
            password=password
        )

        messages.success(request, 'Registro exitoso. Ahora puedes iniciar sesión.')
        return redirect('usuarios:login')

    return render(request, 'usuarios/register.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            if user.rol == 'admin':
                return redirect('usuarios:panel_admin')
            return redirect('usuarios:home')

        messages.error(request, "Credenciales incorrectas")

    return render(request, 'usuarios/login.html')



def logout_view(request):
    logout(request)
    return redirect('usuarios:login')


@login_required
def home(request):
    canchas = Cancha.objects.all()
    return render(request, 'usuarios/home.html', {'canchas': canchas})


# ---------------------------------------------
# UNA ÚNICA VISTA PANEL ADMIN — ARREGLADA
# ---------------------------------------------
from django.utils.timezone import make_aware
from datetime import datetime


@login_required
def panel_admin(request):

    # Solo permite acceso a admins
    if request.user.rol != "admin":
        return redirect('usuarios:home')

    # =========================
    #  PARCHE DE FECHAS
    # =========================
    usuarios = Usuario.objects.all()

    for u in usuarios:
        if isinstance(u.date_joined, str):
            try:
                u.date_joined = make_aware(datetime.fromisoformat(u.date_joined))
                u.save(update_fields=["date_joined"])
            except:
                pass

        if isinstance(u.last_login, str):
            try:
                u.last_login = make_aware(datetime.fromisoformat(u.last_login))
                u.save(update_fields=["last_login"])
            except:
                pass

    # =========================
    #  DATOS PARA EL PANEL
    # =========================
    reservas = Reserva.objects.all()
    canchas = Cancha.objects.all()

    context = {
        'usuarios': usuarios,
        'reservas': reservas,
        'canchas': canchas,
    }

    return render(request, 'usuarios/panel_admin.html', context)
    
@login_required
def usuario_create(request):
    if request.user.rol != "admin":
        return redirect('home')

    form = UsuarioForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('usuarios_list')

    return render(request, 'panel/usuario_form.html', {'form': form})


# ---------------- EDITAR ---------------- #

@login_required
def usuario_edit(request, id):
    if request.user.rol != "admin":
        return redirect('home')

    usuario = get_object_or_404(Usuario, id=id)
    form = UsuarioForm(request.POST or None, instance=usuario)

    if form.is_valid():
        form.save()
        return redirect('usuarios_list')

    return render(request, 'usuarios/usuario_form.html', {'form': form})


# ---------------- ELIMINAR ---------------- #

@login_required
def usuario_delete(request, id):
    if request.user.rol != "admin":
        return redirect('home')

    usuario = get_object_or_404(Usuario, id=id)
    usuario.delete()
    return redirect('usuarios:usuarios_list')

@login_required
def usuarios_list(request):
    if request.user.rol != "admin":
        return redirect('home')

    usuarios = Usuario.objects.all()
    return render(request, 'usuarios/usuario_list.html', {'usuarios': usuarios})

# ---------------- LISTAR ---------------- #

@login_required
def admin_reserva_list(request):
    if request.user.rol != "admin":
        return redirect('usuarios:home')

    reservas = Reserva.objects.all().order_by('-fecha_reserva')

    return render(request, 'reservas/admin_reserva_list.html', {
        'reservas': reservas
    })


# ---------------- CREAR ---------------- #

@login_required
def admin_reserva_create(request):
    if request.user.rol != "admin":
        return redirect('usuarios:home')

    canchas = Cancha.objects.all()
    usuarios = Usuario.objects.all()

    if request.method == 'POST':
        Reserva.objects.create(
            fecha_reserva=request.POST['fecha_reserva'],
            hora_inicio=request.POST['hora_inicio'],
            hora_fin=request.POST['hora_fin'],
            estado=request.POST['estado'],
            cancha_id=request.POST['cancha'],
            usuario_id=request.POST['usuario'],
        )

        return redirect('usuarios:admin_reserva_list')

    return render(request, 'reservas/admin_reserva_create.html', {
        'canchas': canchas,
        'usuarios': usuarios
    })


# ---------------- EDITAR ---------------- #

@login_required
def admin_reserva_edit(request, reserva_id):
    if request.user.rol != "admin":
        return redirect('usuarios:home')

    reserva = get_object_or_404(Reserva, id=reserva_id)
    canchas = Cancha.objects.all()
    usuarios = Usuario.objects.all()

    if request.method == 'POST':
        reserva.fecha_reserva = request.POST['fecha_reserva']
        reserva.hora_inicio = request.POST['hora_inicio']
        reserva.hora_fin = request.POST['hora_fin']
        reserva.estado = request.POST['estado']
        reserva.cancha_id = request.POST['cancha']
        reserva.usuario_id = request.POST['usuario']
        reserva.save()

        return redirect('usuarios:admin_reserva_list')

    return render(request, 'reservas/admin_reserva_edit.html', {
        'reserva': reserva,
        'canchas': canchas,
        'usuarios': usuarios
    })


# ---------------- ELIMINAR ---------------- #

@login_required
def admin_reserva_delete(request, reserva_id):
    if request.user.rol != "admin":
        return redirect('usuarios:home')

    reserva = get_object_or_404(Reserva, id=reserva_id)

    if request.method == 'POST':
        reserva.delete()
        return redirect('usuarios:admin_reserva_list')

    return render(request, 'reservas/admin_reserva_delete.html', {
        'reserva': reserva
    })


# ------------------------------
# CRUD ADMIN - CANCHAS
# ------------------------------

@login_required
def admin_cancha_list(request):
    if request.user.rol != "admin":
        return redirect('usuarios:home')

    canchas = Cancha.objects.all()
    return render(request, "usuarios/admin_cancha_list.html", {"canchas": canchas})


@login_required
def admin_cancha_create(request):
    if request.user.rol != "admin":
        return redirect('usuarios:home')

    if request.method == "POST":
        form = CanchaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("usuarios:admin_cancha_list")
    else:
        form = CanchaForm()

    return render(request, "usuarios/admin_cancha_create.html", {"form": form})


@login_required
def admin_cancha_edit(request, cancha_id):
    if request.user.rol != "admin":
        return redirect('usuarios:home')

    cancha = get_object_or_404(Cancha, id=cancha_id)

    if request.method == "POST":
        form = CanchaForm(request.POST, instance=cancha)
        if form.is_valid():
            form.save()
            return redirect("usuarios:admin_cancha_list")
    else:
        form = CanchaForm(instance=cancha)

    return render(request, "usuarios/admin_cancha_edit.html", {"form": form})


@login_required
def admin_cancha_delete(request, cancha_id):
    if request.user.rol != "admin":
        return redirect('usuarios:home')

    cancha = get_object_or_404(Cancha, id=cancha_id)
    cancha.delete()

    return redirect("usuarios:admin_cancha_list")
