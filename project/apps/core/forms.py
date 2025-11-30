from django import forms
from django.contrib.auth.forms import AuthenticationForm, SetPasswordForm
from .models import Usuario, Alumno, Carrera, Materia, Inscripcion


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label='DNI',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingrese su DNI',
            'autocomplete': 'off'
        })
    )
    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingrese su contraseña'
        })
    )

    def clean_username(self):
        dni = self.cleaned_data.get('username')
        try:
            usuario = Usuario.objects.get(dni=dni)
            self.cleaned_data['username'] = usuario.username
        except Usuario.DoesNotExist:
            raise forms.ValidationError('Usuario no encontrado')
        return self.cleaned_data['username']


class ChangePasswordForm(SetPasswordForm):
    new_password1 = forms.CharField(
        label='Nueva contraseña',
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        help_text='Mínimo 8 caracteres'
    )
    new_password2 = forms.CharField(
        label='Confirmar contraseña',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )


class UsuarioForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        initial='temp123',
        help_text='Contraseña inicial (el usuario deberá cambiarla)'
    )

    class Meta:
        model = Usuario
        fields = ['dni', 'first_name', 'last_name', 'email', 'role']
        widgets = {
            'dni': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'role': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean_dni(self):
        dni = self.cleaned_data.get('dni')
        if Usuario.objects.filter(dni=dni).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Ya existe un usuario con este DNI')
        return dni

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if Usuario.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Ya existe un usuario con este correo')
        return email

    def save(self, commit=True):
        usuario = super().save(commit=False)
        usuario.username = usuario.dni
        if not usuario.pk:
            usuario.set_password(self.cleaned_data['password'])
            usuario.password_changed = False
        if commit:
            usuario.save()
        return usuario


class AlumnoForm(forms.ModelForm):
    class Meta:
        model = Alumno
        fields = ['dni', 'nombre', 'apellido', 'email', 'carrera', 'matricula', 'estado']
        widgets = {
            'dni': forms.TextInput(attrs={'class': 'form-control'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'carrera': forms.Select(attrs={'class': 'form-control'}),
            'matricula': forms.TextInput(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean_dni(self):
        dni = self.cleaned_data.get('dni')
        if Alumno.objects.filter(dni=dni).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Ya existe un alumno con este DNI')
        return dni

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if Alumno.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Ya existe un alumno con este correo')
        return email


class CarreraForm(forms.ModelForm):
    class Meta:
        model = Carrera
        fields = ['nombre', 'descripcion', 'duracion_anos']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'duracion_anos': forms.NumberInput(attrs={'class': 'form-control'}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        if Carrera.objects.filter(nombre=nombre).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Ya existe una carrera con este nombre')
        return nombre


class MateriaForm(forms.ModelForm):
    class Meta:
        model = Materia
        fields = ['nombre', 'carrera', 'codigo', 'creditos', 'cupo_maximo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'carrera': forms.Select(attrs={'class': 'form-control'}),
            'codigo': forms.TextInput(attrs={'class': 'form-control'}),
            'creditos': forms.NumberInput(attrs={'class': 'form-control'}),
            'cupo_maximo': forms.NumberInput(attrs={'class': 'form-control'}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        if Materia.objects.filter(nombre=nombre).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Ya existe una materia con este nombre')
        return nombre

    def clean_codigo(self):
        codigo = self.cleaned_data.get('codigo')
        if Materia.objects.filter(codigo=codigo).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Ya existe una materia con este código')
        return codigo


class InscripcionForm(forms.ModelForm):
    class Meta:
        model = Inscripcion
        fields = ['alumno', 'materia']
        widgets = {
            'alumno': forms.Select(attrs={'class': 'form-control'}),
            'materia': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        alumno = cleaned_data.get('alumno')
        materia = cleaned_data.get('materia')

        if alumno and materia:
            if not materia.tiene_cupo():
                raise forms.ValidationError('No hay cupo disponible en esta materia')
            if Inscripcion.objects.filter(alumno=alumno, materia=materia).exists():
                raise forms.ValidationError('El alumno ya está inscripto en esta materia')
        return cleaned_data


class FiltroMateriaForm(forms.Form):
    carrera = forms.ModelChoiceField(
        queryset=Carrera.objects.all(),
        required=False,
        empty_label='-- Todas las carreras --',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    con_cupo = forms.BooleanField(
        required=False,
        label='Solo materias con cupo disponible',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
