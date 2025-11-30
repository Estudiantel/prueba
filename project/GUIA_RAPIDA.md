# Guía Rápida - Sistema de Gestión Académica

## En 5 Minutos

### 1. Preparar el Ambiente
```bash
# Crear y activar entorno virtual
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# o
venv\Scripts\activate  # Windows

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Inicializar Base de Datos
```bash
python manage.py migrate
python manage.py createsuperuser  # Crear admin
python manage.py crear_datos_prueba  # Datos de prueba (opcional)
```

### 3. Ejecutar el Servidor
```bash
python manage.py runserver
```

Accede a: **http://127.0.0.1:8000/**

---

## Funcionalidades Principales

### Para Administradores
| Tarea | URL |
|-------|-----|
| Ver todos los usuarios | `/academico/usuarios/` |
| Crear usuario | `/academico/usuarios/crear/` |
| Gestionar carreras | `/academico/carreras/` |
| Gestionar materias | `/academico/materias/` |
| Gestionar alumnos | `/academico/alumnos/` |
| Ver todas las inscripciones | `/academico/inscripciones/` |

### Para Alumnos
| Tarea | URL |
|-------|-----|
| Ver panel personal | `/dashboard/` |
| Explorar materias | `/academico/materias/` |
| Mis inscripciones | `/academico/inscripciones/` |
| Inscribirse en materia | `/academico/inscripciones/crear/` |
| Cambiar contraseña | `/auth/cambiar-contrasena/` |

### Para Invitados
| Tarea | URL |
|-------|-----|
| Ver carreras | `/academico/carreras/` |
| Ver materias | `/academico/materias/` |

---

## Datos de Prueba Incluidos

Si ejecutaste `python manage.py crear_datos_prueba`:

**3 Alumnos de prueba:**
- DNI: 10000001 | Contraseña: temp123
- DNI: 10000002 | Contraseña: temp123
- DNI: 10000003 | Contraseña: temp123

**3 Carreras:**
- Ingeniería en Sistemas
- Administración de Empresas
- Electrónica

**7 Materias** distribuidas entre las carreras

---

## Casos de Uso Principales

### Caso 1: Crear un Usuario Administrador
1. Ve a `/auth/login/` e inicia sesión con tu superusuario
2. Ve a `/academico/usuarios/crear/`
3. Completa el formulario con DNI, nombre, email y rol "Administrador"
4. Guarda - el usuario tiene contraseña inicial "temp123"

### Caso 2: Un Alumno se Inscribe en una Materia
1. El alumno inicia sesión con su DNI
2. Se le pide cambiar contraseña (primer acceso)
3. Va a `/academico/materias/`
4. Selecciona una materia y hace clic en "Inscribirse"
5. Confirma la inscripción

### Caso 3: Administrador Elimina una Carrera
1. Administrador va a `/academico/carreras/`
2. Si la carrera NO tiene materias ni alumnos asociados, verá el botón "Eliminar"
3. Confirma la eliminación

### Caso 4: Filtrar Materias
1. Ve a `/academico/materias/`
2. Selecciona una carrera del dropdown
3. Opcionalmente marca "Solo materias con cupo disponible"
4. Haz clic en "Filtrar"

---

## Estructura de la BD

```
Usuario
├── dni (unique)
├── email (unique)
├── role (admin/alumno/invitado)
└── password_changed

Persona (abstracta)
├── dni
├── nombre, apellido
└── email

Alumno (hereda de Persona)
├── usuario (OneToOne)
├── carrera (FK)
└── matricula

Carrera
├── nombre (unique)
├── descripcion
└── duracion_anos

Materia
├── nombre (unique)
├── carrera (FK)
├── codigo (unique)
├── creditos
└── cupo_maximo

Inscripcion
├── alumno (FK)
├── materia (FK)
├── fecha_inscripcion
└── calificacion
```

---

## Validaciones Importantes

✓ **DNI único** - No se puede repetir por usuario/alumno
✓ **Email único** - Cada usuario tiene email diferente
✓ **Cupo de materias** - Se valida antes de inscribirse
✓ **Inscripción única** - Un alumno no se puede inscribir 2 veces en la misma materia
✓ **Integridad referencial** - No se elimina una carrera con materias/alumnos asociados
✓ **Restricción de materias** - No se elimina materia con inscripciones activas

---

## Panel de Administración Django

Accede a: **http://127.0.0.1:8000/admin/**

Aquí puedes:
- Gestionar todos los modelos directamente
- Ver y filtrar datos
- Crear, editar y eliminar registros
- Cambiar roles de usuarios

---

## Roles y Permisos

### ADMINISTRADOR
- Acceso completo
- CRUD en todos los módulos
- Gestión de usuarios
- Ver todas las inscripciones

### ALUMNO
- Ver ofertas académicas
- Inscribirse/desinscribirse en materias
- Ver sus inscripciones
- Cambiar contraseña

### INVITADO
- Ver carreras (solo lectura)
- Ver materias (solo lectura)
- Botón para iniciar sesión

---

## Filtros Disponibles

### En Materias
1. **Filtrar por Carrera** - Dropdown con todas las carreras
2. **Con cupo disponible** - Checkbox para mostrar solo materias con lugares

### En Inscripciones
- Automáticamente filtradas por rol (admin ve todas, alumno ve las suyas)

---

## Mensajes del Sistema

El sistema muestra mensajes automáticamente:
- ✓ **Verde** - Acciones exitosas
- ⚠️ **Amarillo** - Advertencias
- ✗ **Rojo** - Errores
- ℹ️ **Azul** - Información

---

## Troubleshooting

| Problema | Solución |
|----------|----------|
| No puedo iniciar sesión | Verifica que el usuario exista y la contraseña sea correcta |
| Me pide cambiar contraseña | Es normal en primer acceso - completa el cambio |
| No veo las materias | Verifica que tu carrera esté asignada en tu perfil de alumno |
| Cupo lleno | Esa materia alcanzó su límite máximo de inscriptos |
| No puedo eliminar una carrera | Tiene materias o alumnos asociados |
| Error de BD | Ejecuta `python manage.py migrate` |

---

## Próximos Pasos

1. **Crea tu superusuario** - `python manage.py createsuperuser`
2. **Explora el admin** - `/admin/`
3. **Prueba con datos** - `python manage.py crear_datos_prueba`
4. **Prueba todos los roles** - Admin, Alumno, Invitado
5. **Lee el README.md** - Para información técnica completa

---

¡Listo! Ya puedes usar el sistema.
