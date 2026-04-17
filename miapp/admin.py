from django.contrib import admin
from .models import Sexo, Carrera, Estudiante


@admin.register(Sexo)
class SexoAdmin(admin.ModelAdmin):
    list_display = ['descripcion']


@admin.register(Carrera)
class CarreraAdmin(admin.ModelAdmin):
    list_display = ['nombre']


@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'apellido', 'correo', 'sexo', 'carrera']
    list_filter = ['sexo', 'carrera']
    search_fields = ['nombre', 'apellido', 'correo']
