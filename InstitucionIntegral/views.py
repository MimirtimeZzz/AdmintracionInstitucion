from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.db.models import Avg, Count
from .models import (
    InformacionColegio, Usuario, Estudiante, Profesor, 
    Matricula, Nota, AlertaNotaBaja
)


def pagina_publica(request):
    """Página pública del colegio"""
    try:
        info_colegio = InformacionColegio.objects.first()
    except InformacionColegio.DoesNotExist:
        info_colegio = None
    
    context = {
        'info_colegio': info_colegio,
        'total_estudiantes': Estudiante.objects.filter(activo=True).count(),
        'total_profesores': Profesor.objects.filter(activo=True).count(),
    }
    return render(request, 'InstitucionIntegral/pagina_publica.html', context)


@login_required
def dashboard_administrativo(request):
    """Dashboard principal del área administrativa"""
    user = request.user
    
    if user.rol == 'director':
        return dashboard_director(request)
    elif user.rol == 'profesor':
        return dashboard_profesor(request)
    elif user.rol == 'estudiante':
        return dashboard_estudiante(request)
    else:
        messages.error(request, 'No tienes permisos para acceder al área administrativa.')
        return redirect('pagina_publica')


@login_required
def dashboard_director(request):
    """Dashboard específico para el director"""
    if request.user.rol != 'director':
        messages.error(request, 'No tienes permisos de director.')
        return redirect('dashboard_administrativo')
    
    # Estadísticas generales
    total_estudiantes = Estudiante.objects.filter(activo=True).count()
    total_profesores = Profesor.objects.filter(activo=True).count()
    matriculas_activas = Matricula.objects.filter(estado='activa').count()
    notas_bajas = Nota.objects.filter(nota__lt=3.0).count()
    
    # Alertas recientes
    alertas_pendientes = AlertaNotaBaja.objects.filter(enviada=False)[:10]
    
    context = {
        'total_estudiantes': total_estudiantes,
        'total_profesores': total_profesores,
        'matriculas_activas': matriculas_activas,
        'notas_bajas': notas_bajas,
        'alertas_pendientes': alertas_pendientes,
    }
    
    return render(request, 'InstitucionIntegral/dashboard_director.html', context)


@login_required
def dashboard_profesor(request):
    """Dashboard específico para profesores"""
    if request.user.rol != 'profesor':
        messages.error(request, 'No tienes permisos de profesor.')
        return redirect('dashboard_administrativo')
    
    try:
        profesor = request.user.profesor
    except Profesor.DoesNotExist:
        messages.error(request, 'Tu perfil de profesor no está configurado.')
        return redirect('pagina_publica')
    
    # Materias del profesor
    mis_materias = profesor.materias.all()
    
    # Notas recientes que ha registrado
    mis_notas = Nota.objects.filter(profesor=profesor).order_by('-fecha_registro')[:10]
    
    # Estudiantes con notas bajas en sus materias
    notas_bajas = Nota.objects.filter(profesor=profesor, nota__lt=3.0)
    
    context = {
        'profesor': profesor,
        'mis_materias': mis_materias,
        'mis_notas': mis_notas,
        'notas_bajas': notas_bajas,
    }
    
    return render(request, 'InstitucionIntegral/dashboard_profesor.html', context)


@login_required
def dashboard_estudiante(request):
    """Dashboard específico para estudiantes"""
    if request.user.rol != 'estudiante':
        messages.error(request, 'No tienes permisos de estudiante.')
        return redirect('dashboard_administrativo')
    
    try:
        estudiante = request.user.estudiante
    except Estudiante.DoesNotExist:
        messages.error(request, 'Tu perfil de estudiante no está configurado.')
        return redirect('pagina_publica')
    
    # Matrícula actual
    matricula_actual = estudiante.matriculas.filter(estado='activa').first()
    
    # Notas del estudiante
    mis_notas = estudiante.notas.all().order_by('-año_academico', 'materia__nombre')
    
    # Promedio general
    promedio = mis_notas.aggregate(promedio=Avg('nota'))['promedio'] or 0
    
    # Notas bajas
    notas_bajas = mis_notas.filter(nota__lt=3.0)
    
    context = {
        'estudiante': estudiante,
        'matricula_actual': matricula_actual,
        'mis_notas': mis_notas,
        'promedio': round(promedio, 2),
        'notas_bajas': notas_bajas,
    }
    
    return render(request, 'InstitucionIntegral/dashboard_estudiante.html', context)


def login_view(request):
    """Vista de login personalizada"""
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Bienvenido, {user.first_name}!')
            return redirect('dashboard_administrativo')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    
    return render(request, 'InstitucionIntegral/login.html')
