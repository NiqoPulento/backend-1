from django.urls import path, include 
from rest_framework import routers
from unoapp import views

router = routers.DefaultRouter() 
    # este elemento enrutador permite manejar múltiples rutas.
    # esta es la base del conjunto de rutas o la raíz de las rutas
    # acá se manejan las rutas o ENDsPOINTS que pueda tener tu API

router.register(r'Nacionalidad',views.NacionalidadViewSet)
router.register(r'Comuna',views.ComunaViewSet)
router.register(r'Direccion',views.DireccionViewSet)
router.register(r'Autor',views.AutorViewSet)
router.register(r'Biblioteca',views.BibliotecaViewSet)
router.register(r'Lector',views.LectorViewSet)
router.register(r'Prestamo',views.PrestamoViewSet)
router.register(r'Libro',views.LibroViewSet)
    
urlpatterns = [
    path('', include(router.urls)),
]