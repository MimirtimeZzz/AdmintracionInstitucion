from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (
    Usuario, Grado, Materia, Estudiante, Profesor, 
    Matricula, Nota, AlertaNotaBaja, InformacionColegio
)


class UsuarioAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'rol', 'is_staff')
    list_filter = ('rol', 'is_staff', 'is_superuser', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('Información Personal', {
            'fields': ('rol', 'telefono', 'direccion', 'fecha_nacimiento', 'cedula')
        }),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Información Personal', {
            'fields': ('rol', 'telefono', 'direccion', 'fecha_nacimiento', 'cedula')
        }),
    )


class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('codigo_estudiante', 'usuario', 'grado', 'activo', 'fecha_ingreso')
    list_filter = ('grado', 'activo', 'fecha_ingreso')
    search_fields = ('codigo_estudiante', 'usuario__first_name', 'usuario__last_name')


class ProfesorAdmin(admin.ModelAdmin):
    list_display = ('codigo_profesor', 'usuario', 'especialidad', 'activo')
    list_filter = ('especialidad', 'activo', 'fecha_ingreso')
    search_fields = ('codigo_profesor', 'usuario__first_name', 'usuario__last_name')
    filter_horizontal = ('materias',)


class NotaAdmin(admin.ModelAdmin):
    list_display = ('estudiante', 'materia', 'profesor', 'periodo', 'nota', 'año_academico')
    list_filter = ('periodo', 'año_academico', 'materia', 'nota')
    search_fields = ('estudiante__codigo_estudiante', 'estudiante__usuario__first_name')
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.rol == 'profesor':
            return qs.filter(profesor__usuario=request.user)
        return qs


class MatriculaAdmin(admin.ModelAdmin):
    list_display = ('estudiante', 'grado', 'año_academico', 'estado', 'fecha_matricula')
    list_filter = ('año_academico', 'estado', 'grado')
    search_fields = ('estudiante__codigo_estudiante', 'estudiante__usuario__first_name')


class AlertaNotaBajaAdmin(admin.ModelAdmin):
    list_display = ('nota', 'fecha_alerta', 'enviada', 'fecha_envio')
    list_filter = ('enviada', 'fecha_alerta')
    readonly_fields = ('fecha_alerta',)


admin.site.register(Usuario, UsuarioAdmin)
admin.site.register(Grado)
admin.site.register(Materia)
admin.site.register(Estudiante, EstudianteAdmin)
admin.site.register(Profesor, ProfesorAdmin)
admin.site.register(Matricula, MatriculaAdmin)
admin.site.register(Nota, NotaAdmin)
admin.site.register(AlertaNotaBaja, AlertaNotaBajaAdmin)
admin.site.register(InformacionColegio)
