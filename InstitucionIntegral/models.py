from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator


class Usuario(AbstractUser):
    ROLES = [
        ('publico', 'Público General'),
        ('director', 'Director'),
        ('profesor', 'Profesor'),
        ('estudiante', 'Estudiante'),
    ]
    
    rol = models.CharField(max_length=20, choices=ROLES, default='publico')
    telefono = models.CharField(max_length=15, blank=True)
    direccion = models.TextField(blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    cedula = models.CharField(max_length=20, unique=True, null=True, blank=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.get_rol_display()})"


class Grado(models.Model):
    nombre = models.CharField(max_length=50)
    nivel = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(11)])
    descripcion = models.TextField(blank=True)
    
    class Meta:
        ordering = ['nivel']
    
    def __str__(self):
        return f"{self.nombre} - Nivel {self.nivel}"


class Materia(models.Model):
    nombre = models.CharField(max_length=100)
    codigo = models.CharField(max_length=20, unique=True)
    descripcion = models.TextField(blank=True)
    creditos = models.IntegerField(default=1)
    grados = models.ManyToManyField(Grado, related_name='materias')
    
    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Estudiante(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='estudiante')
    codigo_estudiante = models.CharField(max_length=20, unique=True)
    grado = models.ForeignKey(Grado, on_delete=models.SET_NULL, null=True)
    fecha_ingreso = models.DateField()
    activo = models.BooleanField(default=True)
    acudiente_nombre = models.CharField(max_length=200)
    acudiente_telefono = models.CharField(max_length=15)
    acudiente_email = models.EmailField()
    
    def __str__(self):
        return f"{self.codigo_estudiante} - {self.usuario.first_name} {self.usuario.last_name}"


class Profesor(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='profesor')
    codigo_profesor = models.CharField(max_length=20, unique=True)
    especialidad = models.CharField(max_length=100)
    materias = models.ManyToManyField(Materia, related_name='profesores')
    fecha_ingreso = models.DateField()
    activo = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.codigo_profesor} - {self.usuario.first_name} {self.usuario.last_name}"


class Matricula(models.Model):
    ESTADOS = [
        ('activa', 'Activa'),
        ('inactiva', 'Inactiva'),
        ('retirada', 'Retirada'),
        ('graduada', 'Graduada'),
    ]
    
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name='matriculas')
    grado = models.ForeignKey(Grado, on_delete=models.CASCADE)
    año_academico = models.IntegerField()
    fecha_matricula = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='activa')
    observaciones = models.TextField(blank=True)
    
    class Meta:
        unique_together = ['estudiante', 'año_academico']
        ordering = ['-año_academico', 'estudiante__codigo_estudiante']
    
    def __str__(self):
        return f"{self.estudiante.codigo_estudiante} - {self.grado.nombre} ({self.año_academico})"


class Nota(models.Model):
    PERIODOS = [
        ('1', 'Primer Periodo'),
        ('2', 'Segundo Periodo'),
        ('3', 'Tercer Periodo'),
        ('final', 'Nota Final'),
    ]
    
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name='notas')
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE)
    profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE)
    periodo = models.CharField(max_length=10, choices=PERIODOS)
    nota = models.DecimalField(max_digits=4, decimal_places=2, 
                              validators=[MinValueValidator(0.0), MaxValueValidator(5.0)])
    año_academico = models.IntegerField()
    fecha_registro = models.DateTimeField(auto_now_add=True)
    observaciones = models.TextField(blank=True)
    
    class Meta:
        unique_together = ['estudiante', 'materia', 'periodo', 'año_academico']
        ordering = ['-año_academico', 'periodo', 'materia__nombre']
    
    def __str__(self):
        return f"{self.estudiante.codigo_estudiante} - {self.materia.nombre}: {self.nota}"
    
    def es_nota_baja(self):
        return self.nota < 3.0


class AlertaNotaBaja(models.Model):
    nota = models.ForeignKey(Nota, on_delete=models.CASCADE, related_name='alertas')
    fecha_alerta = models.DateTimeField(auto_now_add=True)
    enviada = models.BooleanField(default=False)
    fecha_envio = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"Alerta: {self.nota.estudiante.codigo_estudiante} - {self.nota.materia.nombre}"


class InformacionColegio(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    mision = models.TextField()
    vision = models.TextField()
    direccion = models.CharField(max_length=300)
    telefono = models.CharField(max_length=15)
    email = models.EmailField()
    sitio_web = models.URLField(blank=True)
    logo = models.ImageField(upload_to='colegio/', blank=True)
    
    class Meta:
        verbose_name = 'Información del Colegio'
        verbose_name_plural = 'Información del Colegio'
    
    def __str__(self):
        return self.nombre
