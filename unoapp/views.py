
from django.shortcuts import render, redirect

from django.contrib import messages
from django.contrib.auth import logout, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

from rest_framework.permissions import IsAuthenticated

from rest_framework import viewsets
from rest_framework.authentication import SessionAuthentication

from .serializer import NacionalidadSerializer,ComunaSerializer, DireccionSerializer, AutorSerializer, BibliotecaSerializer, LectorSerializer, PrestamoSerializer, LibroSerializer
from .models import Nacionalidad,Comuna, Direccion, Autor, Biblioteca, Lector, Prestamo, Libro


# Create your views here.

def logout_view(request):
    #para cerrar el usuraio y limpiar sesion
    logout(request)
    #redirige a la pag de inicio
    return redirect('login')

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registro Exitoso. ¡Bienvenido!")
            return redirect('/')
        else:
            messages.error(
                request, "No ha sido posible Registrarlo. Porfavor revise el formulario por errores")
    else:
        form = UserCreationForm()
    return render(request, 'registro.html',{'form': form})



@login_required
def pagina_inicio(request):
    # guarda datos de sesion
    request.session['mensaje_bienvenida'] = '¡ola Bienvenido!'
    #obtiene los datos de SS
    mensaje_bienvenida = request.session.get('mensaje_bienvenida')
    #remover DD de sesion
    if 'mensaje_bienvenida' in request.session:
        del request.session['mensaje_bienvenida']
    return render(request, 'unoapp/inicio.html', {'message': mensaje_bienvenida})

def vista_protegida(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'vista_protegida.html')



#nacionalida
class NacionalidadViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = Nacionalidad.objects.all()
    serializer_class = NacionalidadSerializer

#comuna
class ComunaViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = Comuna.objects.all()
    serializer_class = ComunaSerializer
#Direccion
class DireccionViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = Direccion.objects.all()
    serializer_class = DireccionSerializer
#autor
class AutorViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer
#Biblioteca
class BibliotecaViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = Biblioteca.objects.all()
    serializer_class = BibliotecaSerializer
#lector
class LectorViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = Lector.objects.all()
    serializer_class = LectorSerializer
#pretsamo
class PrestamoViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = Prestamo.objects.all()
    serializer_class = PrestamoSerializer
#libro
class LibroViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer


# acá creamos una QUERY a nuestra tabla, trayendo todos los campos como un objeto.

