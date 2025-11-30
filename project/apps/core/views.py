from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.db.models import Q
from .models import Usuario, Alumno, Carrera, Materia, Inscripcion
from .forms import LoginForm, ChangePasswordForm, UsuarioForm, AlumnoForm, CarreraForm, MateriaForm, InscripcionForm, FiltroMateriaForm


class IndexView(TemplateView):
    template_name = 'index.html'


class LoginView(View):
    def get(self, request):
        form = LoginForm()
        return render(request, 'auth/login.html', {'form': form})

    def post(self, request):
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if not user.password_changed:
                return redirect('change_password')
            return redirect('dashboard')
        return render(request, 'auth/login.html', {'form': form})


class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, 'Sesión cerrada correctamente')
        return redirect('index')


class ChangePasswordView(View):
    @method_decorator(login_required)
    def get(self, request):
        form = ChangePasswordForm(request.user)
        return render(request, 'auth/change_password.html', {'form': form})

    @method_decorator(login_required)
    def post(self, request):
        form = ChangePasswordForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            user.password_changed = True
            user.save()
            messages.success(request, 'Contraseña cambiada correctamente')
            return redirect('dashboard')
        return render(request, 'auth/change_password.html', {'form': form})


@method_decorator(login_required, name='dispatch')
class DashboardView(TemplateView):
    template_name = 'dashboard/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user

        if user.is_admin():
            context['total_usuarios'] = Usuario.objects.count()
            context['total_carreras'] = Carrera.objects.count()
            context['total_materias'] = Materia.objects.count()
            context['total_alumnos'] = Alumno.objects.count()
            context['total_inscripciones'] = Inscripcion.objects.count()
        elif user.is_alumno():
            try:
                alumno = Alumno.objects.get(usuario=user)
                context['alumno'] = alumno
                context['materias_inscriptas'] = alumno.materias_inscriptas()
                context['carrera'] = alumno.carrera
            except Alumno.DoesNotExist:
                context['error'] = 'No se encontró registro de alumno'

        return context


@method_decorator(login_required, name='dispatch')
class UsuarioListView(ListView):
    model = Usuario
    template_name = 'usuarios/lista.html'
    context_object_name = 'usuarios'
    paginate_by = 10

    def get_queryset(self):
        if not self.request.user.is_admin():
            return Usuario.objects.none()
        return Usuario.objects.exclude(role='invitado').order_by('-date_joined')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if not self.request.user.is_admin():
            context['error'] = 'No tienes permiso para acceder'
        return context


@method_decorator(login_required, name='dispatch')
class UsuarioCreateView(CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'usuarios/formulario.html'
    success_url = reverse_lazy('usuarios_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Usuario creado correctamente')
        return super().form_valid(form)


@method_decorator(login_required, name='dispatch')
class UsuarioUpdateView(UpdateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'usuarios/formulario.html'
    success_url = reverse_lazy('usuarios_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Usuario actualizado correctamente')
        return super().form_valid(form)


@method_decorator(login_required, name='dispatch')
class UsuarioDeleteView(DeleteView):
    model = Usuario
    template_name = 'usuarios/confirmar_eliminar.html'
    success_url = reverse_lazy('usuarios_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Usuario eliminado correctamente')
        return super().delete(request, *args, **kwargs)


@method_decorator(login_required, name='dispatch')
class CarreraListView(ListView):
    model = Carrera
    template_name = 'carreras/lista.html'
    context_object_name = 'carreras'
    paginate_by = 10


@method_decorator(login_required, name='dispatch')
class CarreraDetailView(DetailView):
    model = Carrera
    template_name = 'carreras/detalle.html'
    context_object_name = 'carrera'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['materias'] = self.object.materia_set.all()
        return context


@method_decorator(login_required, name='dispatch')
class CarreraCreateView(CreateView):
    model = Carrera
    form_class = CarreraForm
    template_name = 'carreras/formulario.html'
    success_url = reverse_lazy('carreras_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Carrera creada correctamente')
        return super().form_valid(form)


@method_decorator(login_required, name='dispatch')
class CarreraUpdateView(UpdateView):
    model = Carrera
    form_class = CarreraForm
    template_name = 'carreras/formulario.html'
    success_url = reverse_lazy('carreras_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Carrera actualizada correctamente')
        return super().form_valid(form)


@method_decorator(login_required, name='dispatch')
class CarreraDeleteView(DeleteView):
    model = Carrera
    template_name = 'carreras/confirmar_eliminar.html'
    success_url = reverse_lazy('carreras_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        carrera = self.get_object()
        if not carrera.puede_ser_eliminada():
            messages.error(request, 'No se puede eliminar una carrera con materias o alumnos asociados')
            return redirect('carreras_lista')
        return super().dispatch(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Carrera eliminada correctamente')
        return super().delete(request, *args, **kwargs)


@method_decorator(login_required, name='dispatch')
class MateriaListView(ListView):
    model = Materia
    template_name = 'materias/lista.html'
    context_object_name = 'materias'
    paginate_by = 15

    def get_queryset(self):
        queryset = Materia.objects.all()
        carrera_id = self.request.GET.get('carrera')
        con_cupo = self.request.GET.get('con_cupo')

        if carrera_id:
            queryset = queryset.filter(carrera_id=carrera_id)
        if con_cupo:
            materias_con_cupo = [m.id for m in queryset if m.tiene_cupo()]
            queryset = queryset.filter(id__in=materias_con_cupo)

        return queryset.order_by('carrera', 'nombre')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = FiltroMateriaForm(self.request.GET)
        context['carreras'] = Carrera.objects.all()
        return context


@method_decorator(login_required, name='dispatch')
class MateriaDetailView(DetailView):
    model = Materia
    template_name = 'materias/detalle.html'
    context_object_name = 'materia'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['alumnos'] = self.object.inscripcion_set.all()
        context['cupo_disponible'] = self.object.cupo_disponible()
        return context


@method_decorator(login_required, name='dispatch')
class MateriaCreateView(CreateView):
    model = Materia
    form_class = MateriaForm
    template_name = 'materias/formulario.html'
    success_url = reverse_lazy('materias_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Materia creada correctamente')
        return super().form_valid(form)


@method_decorator(login_required, name='dispatch')
class MateriaUpdateView(UpdateView):
    model = Materia
    form_class = MateriaForm
    template_name = 'materias/formulario.html'
    success_url = reverse_lazy('materias_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Materia actualizada correctamente')
        return super().form_valid(form)


@method_decorator(login_required, name='dispatch')
class MateriaDeleteView(DeleteView):
    model = Materia
    template_name = 'materias/confirmar_eliminar.html'
    success_url = reverse_lazy('materias_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        materia = self.get_object()
        if not materia.puede_ser_eliminada():
            messages.error(request, 'No se puede eliminar una materia con inscripciones activas')
            return redirect('materias_lista')
        return super().dispatch(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Materia eliminada correctamente')
        return super().delete(request, *args, **kwargs)


@method_decorator(login_required, name='dispatch')
class AlumnoListView(ListView):
    model = Alumno
    template_name = 'alumnos/lista.html'
    context_object_name = 'alumnos'
    paginate_by = 15

    def get_queryset(self):
        queryset = Alumno.objects.all()
        if not self.request.user.is_admin() and not self.request.user.is_alumno():
            return queryset.none()
        return queryset.order_by('apellido', 'nombre')


@method_decorator(login_required, name='dispatch')
class AlumnoDetailView(DetailView):
    model = Alumno
    template_name = 'alumnos/detalle.html'
    context_object_name = 'alumno'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['materias'] = self.object.materias_inscriptas()
        return context


@method_decorator(login_required, name='dispatch')
class AlumnoCreateView(CreateView):
    model = Alumno
    form_class = AlumnoForm
    template_name = 'alumnos/formulario.html'
    success_url = reverse_lazy('alumnos_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Alumno creado correctamente')
        return super().form_valid(form)


@method_decorator(login_required, name='dispatch')
class AlumnoUpdateView(UpdateView):
    model = Alumno
    form_class = AlumnoForm
    template_name = 'alumnos/formulario.html'
    success_url = reverse_lazy('alumnos_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Alumno actualizado correctamente')
        return super().form_valid(form)


@method_decorator(login_required, name='dispatch')
class AlumnoDeleteView(DeleteView):
    model = Alumno
    template_name = 'alumnos/confirmar_eliminar.html'
    success_url = reverse_lazy('alumnos_lista')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_admin():
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Alumno eliminado correctamente')
        return super().delete(request, *args, **kwargs)


@method_decorator(login_required, name='dispatch')
class InscripcionListView(ListView):
    model = Inscripcion
    template_name = 'inscripciones/lista.html'
    context_object_name = 'inscripciones'
    paginate_by = 20

    def get_queryset(self):
        user = self.request.user
        if user.is_admin():
            return Inscripcion.objects.all().order_by('-fecha_inscripcion')
        elif user.is_alumno():
            try:
                alumno = Alumno.objects.get(usuario=user)
                return Inscripcion.objects.filter(alumno=alumno).order_by('-fecha_inscripcion')
            except Alumno.DoesNotExist:
                return Inscripcion.objects.none()
        return Inscripcion.objects.none()


@method_decorator(login_required, name='dispatch')
class InscripcionCreateView(CreateView):
    model = Inscripcion
    form_class = InscripcionForm
    template_name = 'inscripciones/formulario.html'
    success_url = reverse_lazy('inscripciones_lista')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.is_admin() or request.user.is_alumno()):
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        user = self.request.user
        if user.is_alumno():
            try:
                alumno = Alumno.objects.get(usuario=user)
                if alumno.carrera:
                    kwargs['initial'] = {'alumno': alumno}
                    self.form_class.base_fields['materia'].queryset = Materia.objects.filter(carrera=alumno.carrera)
            except Alumno.DoesNotExist:
                pass
        return kwargs

    def form_valid(self, form):
        try:
            form.instance.full_clean()
            messages.success(self.request, 'Inscripción realizada correctamente')
            return super().form_valid(form)
        except Exception as e:
            messages.error(self.request, f'Error: {str(e)}')
            return self.form_invalid(form)


@method_decorator(login_required, name='dispatch')
class InscripcionDeleteView(DeleteView):
    model = Inscripcion
    template_name = 'inscripciones/confirmar_eliminar.html'
    success_url = reverse_lazy('inscripciones_lista')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.is_admin() or request.user.is_alumno()):
            return HttpResponseForbidden('No tienes permiso')
        return super().dispatch(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Inscripción eliminada correctamente')
        return super().delete(request, *args, **kwargs)
