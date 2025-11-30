# Sistema de Gestión Académica - Django

Sistema web completo para la gestión académica de una institución educativa, desarrollado con Django 4.2 y Bootstrap 5.

## Requisitos

- Python 3.8+
- pip (gestor de paquetes de Python)
- Virtual Environment (recomendado)

## Instalación

### 1. Clonar el repositorio
```bash
git clone <tu-repositorio>
cd proyecto-django
```

### 2. Crear y activar el ambiente virtual

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Realizar migraciones
```bash
python manage.py migrate
```

### 5. Crear superusuario (Administrador)
```bash
python manage.py createsuperuser
```

Sigue las instrucciones en pantalla. Por ejemplo:
- DNI: 12345678
- Email: admin@example.com
- Password: (ingresa una contraseña)

### 6. Ejecutar el servidor
```bash
python manage.py runserver
```

El sistema estará disponible en: `http://127.0.0.1:8000/`

## Estructura del Proyecto

```
proyecto/
├── config/                 # Configuración de Django
│   ├── settings.py        # Configuraciones principales
│   ├── urls.py            # URLs principales
│   └── wsgi.py            # WSGI
├── apps/
│   ├── core/              # App principal (autenticación, usuarios)
│   │   ├── models.py      # Modelos (Usuario, Alumno, Persona, etc.)
│   │   ├── views.py       # Vistas (CRUD operations)
│   │   ├── forms.py       # Formularios Django
│   │   ├── urls_auth.py   # URLs de autenticación
│   │   └── admin.py       # Configuración del admin
│   └── academico/         # App académica (URLs principales)
│       └── urls.py        # URLs académicas
├── templates/             # Templates HTML
│   ├── base.html          # Template base
│   ├── auth/              # Templates de autenticación
│   ├── dashboard/         # Dashboard
│   ├── usuarios/          # Templates de usuarios
│   ├── carreras/          # Templates de carreras
│   ├── materias/          # Templates de materias
│   ├── alumnos/           # Templates de alumnos
│   └── inscripciones/     # Templates de inscripciones
├── manage.py              # Script de administración
├── requirements.txt       # Dependencias
└── db.sqlite3            # Base de datos (creada automáticamente)
```

## Modelos de Base de Datos

### Usuario
- Extiende AbstractUser de Django
- Campos: dni, role, password_changed
- Roles: Administrador, Alumno, Invitado

### Persona (Abstracta)
- Clase base para Alumno
- Campos: dni, nombre, apellido, email

### Alumno
- Hereda de Persona
- Relacionado con Usuario (OneToOneField)
- Relacionado con Carrera (ForeignKey)
- Campos: carrera, matricula, estado

### Carrera
- Campos: nombre, descripcion, duracion_anos

### Materia
- Relacionada con Carrera
- Campos: nombre, codigo, creditos, cupo_maximo

### Inscripcion
- Tabla intermedia Alumno-Materia
- Campos: alumno, materia, fecha_inscripcion, calificacion

## Funcionalidades Principales

### Autenticación
- Login con DNI y contraseña
- Cambio obligatorio de contraseña al primer acceso
- Sistema de roles diferenciados

### Administrador
- CRUD completo: Usuarios, Carreras, Materias, Alumnos
- Gestión de inscripciones
- Validaciones de integridad referencial
- Panel de estadísticas

### Alumno
- Ver carreras y materias disponibles
- Inscribirse en materias (con validación de cupo)
- Darse de baja de materias
- Ver sus inscripciones

### Invitado
- Acceso de solo lectura a carreras y materias
- Opción de iniciar sesión

## Filtros Obligatorios

1. **Filtrar Materias por Carrera**: En la lista de materias, selector para filtrar por carrera
2. **Materias con Cupo Disponible**: Checkbox para mostrar solo materias con cupo

## Validaciones

- DNI único por usuario/alumno
- Email único
- Nombres de carrera y materia únicos
- Validación de cupo máximo en inscripciones
- Prevención de inscripciones duplicadas
- Validación de integridad referencial en eliminaciones

## Restricciones de Eliminación

- No se puede eliminar una Carrera si tiene Materias o Alumnos asociados
- No se puede eliminar una Materia si tiene Inscripciones activas

## Acceso al Admin de Django

1. Ve a: `http://127.0.0.1:8000/admin/`
2. Inicia sesión con las credenciales del superusuario
3. Aquí puedes gestionar todos los modelos directamente

## Datos de Prueba

Para crear datos de prueba, ejecuta:

```bash
python manage.py shell
```

Luego en la consola Python:

```python
from apps.core.models import Carrera, Materia, Alumno, Usuario, Inscripcion

# Crear carrera
carrera = Carrera.objects.create(
    nombre="Ingeniería en Sistemas",
    descripcion="Carrera de 4 años",
    duracion_anos=4
)

# Crear materia
materia = Materia.objects.create(
    nombre="Python Avanzado",
    carrera=carrera,
    codigo="IS101",
    creditos=4,
    cupo_maximo=50
)

# Crear usuario
usuario = Usuario.objects.create_user(
    dni="12345679",
    username="12345679",
    email="alumno@example.com",
    first_name="Juan",
    last_name="Pérez",
    role="alumno",
    password="temp123"
)

# Crear alumno
alumno = Alumno.objects.create(
    dni="12345679",
    nombre="Juan",
    apellido="Pérez",
    email="alumno@example.com",
    carrera=carrera,
    matricula="ALU001",
    usuario=usuario
)

# Crear inscripción
inscripcion = Inscripcion.objects.create(
    alumno=alumno,
    materia=materia
)

exit()
```

## Principios Implementados

### POO
- **Encapsulamiento**: Métodos privados, propiedades
- **Abstracción**: Clase Persona abstracta, servicios de negocio
- **Herencia**: Alumno hereda de Persona
- **Polimorfismo**: Vistas genéricas de Django

### Arquitectura en Capas
- **Presentación**: Templates HTML con Bootstrap 5
- **Lógica de Negocio**: Vistas, Forms, Servicios
- **Persistencia**: Modelos Django con ORM

### Buenas Prácticas
- Separación de responsabilidades
- Reutilización de código (CBV, Forms)
- Validaciones en formularios y modelos
- Uso de templates heredados
- Manejo de excepciones
- Paginación de resultados
- Mensajes al usuario

## Notas de Desarrollo

- El sistema usa SQLite por defecto (adecuado para desarrollo)
- Para producción, cambiar a PostgreSQL en `config/settings.py`
- Las migraciones se generan automáticamente con: `python manage.py makemigrations`
- Los logs de errores se muestran en la consola durante desarrollo (DEBUG=True)

## Solución de Problemas

### Error: "No existe la tabla"
```bash
python manage.py migrate
```

### Error: "Static files not found"
```bash
python manage.py collectstatic
```

### Limpiar la base de datos
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## Autor
Proyecto para Instituto Superior de Formación Técnica Municipal "Leopoldo Marechal"

## Licencia
Este proyecto es de uso educativo.
