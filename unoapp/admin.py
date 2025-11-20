from django.contrib import admin
from .models import Comuna, Nacionalidad, Direccion, Autor, Biblioteca, Lector, Prestamo, Libro
# Register your models here.

admin.site.register(Comuna)
admin.site.register(Nacionalidad)
admin.site.register(Direccion)
admin.site.register(Autor)
admin.site.register(Biblioteca)
admin.site.register(Lector)
admin.site.register(Prestamo)
admin.site.register(Libro)