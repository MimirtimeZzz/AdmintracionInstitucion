# Sistema de Gestión de Matrículas - Administración Institución

Sistema web desarrollado en Django para la administración integral de una institución educativa, permitiendo la gestión de estudiantes, profesores, matrículas y calificaciones.

## Características

- **Gestión de Usuarios**: Sistema de roles diferenciado (Director, Profesor, Estudiante, Público)
- **Administración de Estudiantes**: Registro completo con datos del acudiente
- **Gestión de Profesores**: Asignación de materias y especialidades
- **Sistema de Matrículas**: Control de matrículas por año académico
- **Calificaciones**: Registro de notas por períodos con alertas de bajo rendimiento
- **Dashboard Personalizado**: Vistas específicas según el rol del usuario
- **Página Pública**: Información institucional visible para todos

## Tecnologías Utilizadas

- **Backend**: Django 5.2.5
- **Base de Datos**: SQLite (configurable para PostgreSQL/MySQL)
- **Frontend**: HTML, CSS (Django Templates)
- **Manejo de Imágenes**: Pillow

## Requisitos del Sistema

- Python 3.8+
- Django 5.2.5
- Pillow (para manejo de imágenes)

## Instalación

1. Clona el repositorio:
```bash
git clone https://github.com/MimirtimeZzz/AdmintracionInstitucion.git
cd AdmintracionInstitucion
```

2. Crea un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

4. Ejecuta las migraciones:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Crea un superusuario:
```bash
python manage.py createsuperuser
```

6. Carga datos de prueba (opcional):
```bash
python manage.py poblar_datos
```

7. Ejecuta el servidor:
```bash
python manage.py runserver
```

## Estructura del Proyecto

```
AdmintracionInstitucion/
├── AdmintracionInstitucion/    # Configuración principal
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── InstitucionIntegral/        # Aplicación principal
│   ├── models.py              # Modelos de datos
│   ├── views.py               # Vistas y lógica
│   ├── urls.py                # URLs de la aplicación
│   ├── admin.py               # Configuración del admin
│   └── management/            # Comandos personalizados
├── requirements.txt           # Dependencias
└── manage.py                 # Gestor de Django
```

## Modelos Principales

- **Usuario**: Modelo personalizado con sistema de roles
- **Estudiante**: Información completa del estudiante y acudiente
- **Profesor**: Datos profesionales y materias asignadas
- **Grado**: Niveles educativos (1-11)
- **Materia**: Asignaturas con códigos y créditos
- **Matricula**: Registro de matrículas por año académico
- **Nota**: Calificaciones por períodos con validaciones
- **InformacionColegio**: Datos institucionales y configuración

## Funcionalidades por Rol

### Director
- Dashboard con estadísticas generales
- Gestión completa de usuarios
- Supervisión de alertas académicas
- Reportes administrativos

### Profesor
- Registro y consulta de calificaciones
- Vista de materias asignadas
- Seguimiento a estudiantes con bajo rendimiento

### Estudiante
- Consulta de calificaciones
- Visualización de promedio académico
- Información de matrícula actual

## Comandos Personalizados

- `python manage.py poblar_datos`: Carga datos de prueba en la base de datos

## Contribución

1. Fork el proyecto
2. Crea tu rama de funcionalidad (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo LICENSE para detalles.

## Contacto

Para consultas o soporte, contacta al desarrollador a través de GitHub.
