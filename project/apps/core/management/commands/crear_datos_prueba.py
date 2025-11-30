from django.core.management.base import BaseCommand
from apps.core.models import Usuario, Carrera, Materia, Alumno, Inscripcion


class Command(BaseCommand):
    help = 'Crea datos de prueba para el sistema académico'

    def handle(self, *args, **options):
        self.stdout.write('Creando datos de prueba...')

        carreras_data = [
            {
                'nombre': 'Ingeniería en Sistemas',
                'descripcion': 'Carrera de 4 años orientada al desarrollo de software',
                'duracion_anos': 4
            },
            {
                'nombre': 'Administración de Empresas',
                'descripcion': 'Carrera de 3 años en gestión empresarial',
                'duracion_anos': 3
            },
            {
                'nombre': 'Electrónica',
                'descripcion': 'Carrera técnica de 4 años',
                'duracion_anos': 4
            }
        ]

        carreras = {}
        for data in carreras_data:
            carrera, created = Carrera.objects.get_or_create(
                nombre=data['nombre'],
                defaults={'descripcion': data['descripcion'], 'duracion_anos': data['duracion_anos']}
            )
            carreras[data['nombre']] = carrera
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Carrera creada: {carrera.nombre}'))

        materias_data = [
            {'nombre': 'Python Avanzado', 'carrera': 'Ingeniería en Sistemas', 'codigo': 'IS101', 'creditos': 4, 'cupo': 50},
            {'nombre': 'Bases de Datos', 'carrera': 'Ingeniería en Sistemas', 'codigo': 'IS102', 'creditos': 3, 'cupo': 45},
            {'nombre': 'Web Development', 'carrera': 'Ingeniería en Sistemas', 'codigo': 'IS103', 'creditos': 4, 'cupo': 40},
            {'nombre': 'Contabilidad', 'carrera': 'Administración de Empresas', 'codigo': 'AE101', 'creditos': 3, 'cupo': 60},
            {'nombre': 'Marketing Digital', 'carrera': 'Administración de Empresas', 'codigo': 'AE102', 'creditos': 3, 'cupo': 55},
            {'nombre': 'Circuitos Electrónicos', 'carrera': 'Electrónica', 'codigo': 'EL101', 'creditos': 4, 'cupo': 35},
            {'nombre': 'Microcontroladores', 'carrera': 'Electrónica', 'codigo': 'EL102', 'creditos': 4, 'cupo': 30},
        ]

        for data in materias_data:
            materia, created = Materia.objects.get_or_create(
                codigo=data['codigo'],
                defaults={
                    'nombre': data['nombre'],
                    'carrera': carreras[data['carrera']],
                    'creditos': data['creditos'],
                    'cupo_maximo': data['cupo']
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Materia creada: {materia.nombre}'))

        usuarios_data = [
            {'dni': '10000001', 'email': 'alumno1@example.com', 'nombre': 'Juan', 'apellido': 'Pérez', 'rol': 'alumno'},
            {'dni': '10000002', 'email': 'alumno2@example.com', 'nombre': 'María', 'apellido': 'García', 'rol': 'alumno'},
            {'dni': '10000003', 'email': 'alumno3@example.com', 'nombre': 'Carlos', 'apellido': 'López', 'rol': 'alumno'},
        ]

        for data in usuarios_data:
            usuario, created = Usuario.objects.get_or_create(
                dni=data['dni'],
                defaults={
                    'username': data['dni'],
                    'email': data['email'],
                    'first_name': data['nombre'],
                    'last_name': data['apellido'],
                    'role': data['rol'],
                    'password_changed': False
                }
            )
            if created:
                usuario.set_password('temp123')
                usuario.save()
                self.stdout.write(self.style.SUCCESS(f'✓ Usuario creado: {usuario.get_full_name()} ({data["rol"]})'))

                if data['rol'] == 'alumno':
                    carrera = list(carreras.values())[0]
                    alumno = Alumno.objects.create(
                        dni=data['dni'],
                        nombre=data['nombre'],
                        apellido=data['apellido'],
                        email=data['email'],
                        carrera=carrera,
                        matricula=f"ALU{data['dni'][-4:]}",
                        usuario=usuario
                    )
                    self.stdout.write(self.style.SUCCESS(f'✓ Alumno creado: {alumno.nombre_completo()}'))

        self.stdout.write(self.style.SUCCESS('\n✓ Datos de prueba creados exitosamente'))
        self.stdout.write('\nCredenciales de prueba:')
        self.stdout.write('Usuario: 10000001 | Contraseña: temp123')
        self.stdout.write('Usuario: 10000002 | Contraseña: temp123')
        self.stdout.write('Usuario: 10000003 | Contraseña: temp123')
