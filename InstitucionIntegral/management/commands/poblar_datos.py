from django.core.management.base import BaseCommand
from django.utils import timezone
from InstitucionIntegral.models import (
    Usuario, Grado, Materia, Estudiante, Profesor, 
    Matricula, InformacionColegio
)
from datetime import date


class Command(BaseCommand):
    help = 'Poblar datos iniciales del colegio'

    def handle(self, *args, **options):
        self.stdout.write('Creando datos iniciales...')
        
        # Información del colegio
        info_colegio, created = InformacionColegio.objects.get_or_create(
            nombre="Colegio Excelencia Académica",
            defaults={
                'descripcion': 'Un colegio comprometido con la formación integral de nuestros estudiantes.',
                'mision': 'Formar ciudadanos íntegros, críticos y competentes para enfrentar los desafíos del siglo XXI.',
                'vision': 'Ser reconocidos como la institución educativa líder en formación académica y valores.',
                'direccion': 'Calle 123 #45-67, Ciudad',
                'telefono': '123-456-7890',
                'email': 'info@colegioexcelencia.edu.co',
                'sitio_web': 'https://colegioexcelencia.edu.co'
            }
        )
        
        if created:
            self.stdout.write(f'✓ Información del colegio creada: {info_colegio.nombre}')
        else:
            self.stdout.write(f'✓ Información del colegio ya existe: {info_colegio.nombre}')

        # Crear grados
        grados_data = [
            ('Preescolar', 0), ('Primero', 1), ('Segundo', 2), ('Tercero', 3),
            ('Cuarto', 4), ('Quinto', 5), ('Sexto', 6), ('Séptimo', 7),
            ('Octavo', 8), ('Noveno', 9), ('Décimo', 10), ('Once', 11)
        ]
        
        for nombre, nivel in grados_data:
            grado, created = Grado.objects.get_or_create(
                nombre=nombre,
                nivel=nivel,
                defaults={'descripcion': f'Grado {nombre}'}
            )
            if created:
                self.stdout.write(f'✓ Grado creado: {grado}')

        # Crear materias
        materias_data = [
            ('MAT001', 'Matemáticas'),
            ('ESP001', 'Español'),
            ('CIE001', 'Ciencias Naturales'),
            ('SOC001', 'Ciencias Sociales'),
            ('ING001', 'Inglés'),
            ('EDU001', 'Educación Física'),
            ('ART001', 'Artes'),
            ('INF001', 'Informática'),
            ('FIL001', 'Filosofía'),
            ('QUI001', 'Química'),
            ('FIS001', 'Física'),
            ('BIO001', 'Biología'),
        ]

        for codigo, nombre in materias_data:
            materia, created = Materia.objects.get_or_create(
                codigo=codigo,
                defaults={
                    'nombre': nombre,
                    'descripcion': f'Materia de {nombre}',
                    'creditos': 3
                }
            )
            if created:
                self.stdout.write(f'✓ Materia creada: {materia}')

        # Crear director
        director_user, created = Usuario.objects.get_or_create(
            username='director',
            defaults={
                'email': 'director@colegio.com',
                'first_name': 'Carlos',
                'last_name': 'Rodríguez',
                'rol': 'director',
                'is_staff': True,
                'telefono': '123-456-7891',
                'cedula': '12345678'
            }
        )
        if created:
            director_user.set_password('director123')
            director_user.save()
            self.stdout.write(f'✓ Director creado: {director_user}')

        # Crear profesores
        profesores_data = [
            ('prof001', 'María', 'González', 'Matemáticas', ['MAT001']),
            ('prof002', 'Juan', 'Pérez', 'Español', ['ESP001']),
            ('prof003', 'Ana', 'López', 'Ciencias', ['CIE001', 'QUI001', 'FIS001', 'BIO001']),
            ('prof004', 'Luis', 'Martínez', 'Sociales', ['SOC001', 'FIL001']),
            ('prof005', 'Carmen', 'Silva', 'Inglés', ['ING001']),
        ]

        for codigo, nombre, apellido, especialidad, materias_codigos in profesores_data:
            # Crear usuario profesor
            profesor_user, created = Usuario.objects.get_or_create(
                username=codigo,
                defaults={
                    'email': f'{codigo}@colegio.com',
                    'first_name': nombre,
                    'last_name': apellido,
                    'rol': 'profesor',
                    'is_staff': True,
                    'telefono': f'123-456-789{codigo[-1]}',
                    'cedula': f'876543{codigo[-2:]}'
                }
            )
            if created:
                profesor_user.set_password('profesor123')
                profesor_user.save()
                self.stdout.write(f'✓ Usuario profesor creado: {profesor_user}')

            # Crear perfil de profesor
            profesor, created = Profesor.objects.get_or_create(
                usuario=profesor_user,
                defaults={
                    'codigo_profesor': codigo.upper(),
                    'especialidad': especialidad,
                    'fecha_ingreso': date.today(),
                    'activo': True
                }
            )
            
            if created:
                # Asignar materias
                for materia_codigo in materias_codigos:
                    try:
                        materia = Materia.objects.get(codigo=materia_codigo)
                        profesor.materias.add(materia)
                    except Materia.DoesNotExist:
                        pass
                
                self.stdout.write(f'✓ Profesor creado: {profesor}')

        # Crear algunos estudiantes de ejemplo
        estudiantes_data = [
            ('est001', 'Pedro', 'Ramírez', 'Ana Ramírez', '321-654-9870'),
            ('est002', 'Sofia', 'Torres', 'Carlos Torres', '321-654-9871'),
            ('est003', 'Miguel', 'Herrera', 'Lucia Herrera', '321-654-9872'),
        ]

        grado_quinto = Grado.objects.get(nombre='Quinto')
        
        for codigo, nombre, apellido, acudiente, tel_acudiente in estudiantes_data:
            # Crear usuario estudiante
            estudiante_user, created = Usuario.objects.get_or_create(
                username=codigo,
                defaults={
                    'email': f'{codigo}@estudiante.colegio.com',
                    'first_name': nombre,
                    'last_name': apellido,
                    'rol': 'estudiante',
                    'fecha_nacimiento': date(2010, 1, 1),
                    'cedula': f'100200{codigo[-3:]}'
                }
            )
            if created:
                estudiante_user.set_password('estudiante123')
                estudiante_user.save()
                self.stdout.write(f'✓ Usuario estudiante creado: {estudiante_user}')

            # Crear perfil de estudiante
            estudiante, created = Estudiante.objects.get_or_create(
                usuario=estudiante_user,
                defaults={
                    'codigo_estudiante': codigo.upper(),
                    'grado': grado_quinto,
                    'fecha_ingreso': date.today(),
                    'activo': True,
                    'acudiente_nombre': acudiente,
                    'acudiente_telefono': tel_acudiente,
                    'acudiente_email': f'{acudiente.lower().replace(" ", ".")}@gmail.com'
                }
            )
            
            if created:
                # Crear matrícula
                Matricula.objects.get_or_create(
                    estudiante=estudiante,
                    año_academico=2024,
                    defaults={
                        'grado': grado_quinto,
                        'estado': 'activa'
                    }
                )
                self.stdout.write(f'✓ Estudiante y matrícula creados: {estudiante}')

        self.stdout.write(
            self.style.SUCCESS('✅ Datos iniciales creados exitosamente!')
        )
        self.stdout.write('Usuarios creados:')
        self.stdout.write('- admin (superusuario): admin / [la contraseña que configuraste]')
        self.stdout.write('- director: director / director123')
        self.stdout.write('- prof001: prof001 / profesor123')
        self.stdout.write('- prof002: prof002 / profesor123')
        self.stdout.write('- est001: est001 / estudiante123')
