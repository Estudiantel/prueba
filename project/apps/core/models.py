from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError


class Usuario(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Administrador'),
        ('alumno', 'Alumno'),
        ('invitado', 'Invitado'),
    )

    dni = models.CharField(max_length=15, unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='invitado')
    password_changed = models.BooleanField(default=False)

    class Meta:
        db_table = 'usuarios'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return f"{self.get_full_name()} ({self.dni})"

    def is_admin(self):
        return self.role == 'admin'

    def is_alumno(self):
        return self.role == 'alumno'

    def is_invitado(self):
        return self.role == 'invitado'


class Persona(models.Model):
    class Meta:
        abstract = True

    dni = models.CharField(max_length=15, unique=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"


class Carrera(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)
    duracion_anos = models.PositiveIntegerField(default=4)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'carreras'
        verbose_name = 'Carrera'
        verbose_name_plural = 'Carreras'

    def __str__(self):
        return self.nombre

    def puede_ser_eliminada(self):
        return not self.alumno_set.exists() and not self.materia_set.exists()


class Materia(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    carrera = models.ForeignKey(Carrera, on_delete=models.CASCADE)
    codigo = models.CharField(max_length=20, unique=True)
    creditos = models.PositiveIntegerField()
    cupo_maximo = models.PositiveIntegerField(default=50)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'materias'
        verbose_name = 'Materia'
        verbose_name_plural = 'Materias'
        unique_together = ('nombre', 'carrera')

    def __str__(self):
        return f"{self.nombre} ({self.codigo})"

    def cantidad_inscriptos(self):
        return self.inscripcion_set.count()

    def cupo_disponible(self):
        return self.cupo_maximo - self.cantidad_inscriptos()

    def tiene_cupo(self):
        return self.cupo_disponible() > 0

    def puede_ser_eliminada(self):
        return not self.inscripcion_set.exists()


class Alumno(Persona):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, null=True, blank=True)
    carrera = models.ForeignKey(Carrera, on_delete=models.SET_NULL, null=True, blank=True)
    matricula = models.CharField(max_length=20, unique=True, blank=True)
    estado = models.CharField(max_length=20, default='activo', choices=[('activo', 'Activo'), ('inactivo', 'Inactivo')])

    class Meta:
        db_table = 'alumnos'
        verbose_name = 'Alumno'
        verbose_name_plural = 'Alumnos'

    def materias_inscriptas(self):
        return Materia.objects.filter(inscripcion__alumno=self).distinct()

    def cantidad_materias_inscriptas(self):
        return self.materias_inscriptas().count()


class Inscripcion(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE)
    fecha_inscripcion = models.DateTimeField(auto_now_add=True)
    calificacion = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = 'inscripciones'
        verbose_name = 'Inscripción'
        verbose_name_plural = 'Inscripciones'
        unique_together = ('alumno', 'materia')

    def __str__(self):
        return f"{self.alumno.nombre_completo()} - {self.materia.nombre}"

    def clean(self):
        if not self.materia.tiene_cupo():
            raise ValidationError('No hay cupo disponible en esta materia')

        if Inscripcion.objects.filter(alumno=self.alumno, materia=self.materia).exists():
            raise ValidationError('El alumno ya está inscripto en esta materia')
