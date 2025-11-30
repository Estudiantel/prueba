from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Usuario, Alumno, Carrera, Materia, Inscripcion


@admin.register(Usuario)
class UsuarioAdmin(BaseUserAdmin):
    list_display = ('dni', 'email', 'first_name', 'last_name', 'role', 'is_active')
    list_filter = ('role', 'is_active', 'date_joined')
    search_fields = ('dni', 'email', 'first_name', 'last_name')
    ordering = ('-date_joined',)
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Información académica', {'fields': ('dni', 'role', 'password_changed')}),
    )


@admin.register(Carrera)
class CarreraAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'duracion_anos', 'fecha_creacion')
    search_fields = ('nombre',)
    ordering = ('nombre',)


@admin.register(Materia)
class MateriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'codigo', 'carrera', 'creditos', 'cupo_maximo', 'cantidad_inscriptos')
    list_filter = ('carrera', 'creditos')
    search_fields = ('nombre', 'codigo')
    ordering = ('carrera', 'nombre')


@admin.register(Alumno)
class AlumnoAdmin(admin.ModelAdmin):
    list_display = ('nombre_completo', 'dni', 'email', 'carrera', 'matricula', 'estado')
    list_filter = ('carrera', 'estado')
    search_fields = ('dni', 'nombre', 'apellido', 'email')
    ordering = ('apellido', 'nombre')


@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ('alumno', 'materia', 'fecha_inscripcion', 'calificacion')
    list_filter = ('materia__carrera', 'fecha_inscripcion')
    search_fields = ('alumno__nombre', 'alumno__apellido', 'materia__nombre')
    ordering = ('-fecha_inscripcion',)
