from django.core.exceptions import ValidationError
from .models import Usuario, Alumno, Carrera, Materia, Inscripcion


class UsuarioService:
    @staticmethod
    def crear_usuario(dni, email, nombre, apellido, rol):
        if Usuario.objects.filter(dni=dni).exists():
            raise ValidationError('Ya existe un usuario con este DNI')

        if Usuario.objects.filter(email=email).exists():
            raise ValidationError('Ya existe un usuario con este email')

        usuario = Usuario.objects.create_user(
            dni=dni,
            username=dni,
            email=email,
            first_name=nombre,
            last_name=apellido,
            role=rol,
            password='temp123',
            password_changed=False
        )

        if rol == 'alumno':
            Alumno.objects.create(
                dni=dni,
                nombre=nombre,
                apellido=apellido,
                email=email,
                usuario=usuario
            )

        return usuario

    @staticmethod
    def cambiar_contraseña(usuario, nueva_contraseña):
        usuario.set_password(nueva_contraseña)
        usuario.password_changed = True
        usuario.save()
        return usuario


class CarreraService:
    @staticmethod
    def puede_eliminarse(carrera):
        return not carrera.alumno_set.exists() and not carrera.materia_set.exists()

    @staticmethod
    def obtener_estadisticas(carrera):
        return {
            'total_alumnos': carrera.alumno_set.count(),
            'total_materias': carrera.materia_set.count(),
            'total_inscripciones': Inscripcion.objects.filter(
                materia__carrera=carrera
            ).count()
        }


class MateriaService:
    @staticmethod
    def puede_eliminarse(materia):
        return not materia.inscripcion_set.exists()

    @staticmethod
    def tiene_cupo_disponible(materia):
        return materia.cantidad_inscriptos() < materia.cupo_maximo

    @staticmethod
    def obtener_materias_con_cupo(carrera=None):
        queryset = Materia.objects.all()
        if carrera:
            queryset = queryset.filter(carrera=carrera)

        materias_con_cupo = []
        for materia in queryset:
            if materia.tiene_cupo():
                materias_con_cupo.append(materia)

        return materias_con_cupo


class AlumnoService:
    @staticmethod
    def obtener_materias_disponibles(alumno):
        if not alumno.carrera:
            return Materia.objects.none()

        inscriptos = alumno.materias_inscriptas().values_list('id', flat=True)
        return Materia.objects.filter(
            carrera=alumno.carrera
        ).exclude(id__in=inscriptos)

    @staticmethod
    def puede_inscribirse(alumno, materia):
        if materia.cantidad_inscriptos() >= materia.cupo_maximo:
            return False, 'No hay cupo disponible'

        if Inscripcion.objects.filter(alumno=alumno, materia=materia).exists():
            return False, 'Ya estás inscripto en esta materia'

        return True, 'Puedes inscribirte'

    @staticmethod
    def obtener_estadisticas(alumno):
        return {
            'total_materias_inscriptas': alumno.cantidad_materias_inscriptas(),
            'total_creditos': alumno.materias_inscriptas().aggregate(
                total=sum('creditos')
            )['total'] or 0
        }


class InscripcionService:
    @staticmethod
    def crear_inscripcion(alumno, materia):
        puede, mensaje = AlumnoService.puede_inscribirse(alumno, materia)

        if not puede:
            raise ValidationError(mensaje)

        inscripcion = Inscripcion.objects.create(
            alumno=alumno,
            materia=materia
        )

        return inscripcion

    @staticmethod
    def dar_de_baja(inscripcion):
        inscripcion.delete()
        return True

    @staticmethod
    def obtener_inscripciones_por_alumno(alumno):
        return Inscripcion.objects.filter(alumno=alumno).order_by('-fecha_inscripcion')

    @staticmethod
    def obtener_inscripciones_por_materia(materia):
        return Inscripcion.objects.filter(materia=materia).select_related('alumno')
