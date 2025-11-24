from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario


class CustomUserAdmin(UserAdmin):
    model = Usuario
    list_display = ('username', 'correo', 'rol', 'is_staff')

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Información personal', {'fields': ('correo', 'num_celular')}),
        ('Permisos', {
            'fields': (
                'rol',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions',
            )
        }),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'correo', 'password1', 'password2', 'rol'),
        }),
    )


admin.site.register(Usuario, CustomUserAdmin)


