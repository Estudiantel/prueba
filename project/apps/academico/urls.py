from django.urls import path
from apps.core.views import (
    UsuarioListView, UsuarioCreateView, UsuarioUpdateView, UsuarioDeleteView,
    CarreraListView, CarreraDetailView, CarreraCreateView, CarreraUpdateView, CarreraDeleteView,
    MateriaListView, MateriaDetailView, MateriaCreateView, MateriaUpdateView, MateriaDeleteView,
    AlumnoListView, AlumnoDetailView, AlumnoCreateView, AlumnoUpdateView, AlumnoDeleteView,
    InscripcionListView, InscripcionCreateView, InscripcionDeleteView,
)

urlpatterns = [
    path('usuarios/', UsuarioListView.as_view(), name='usuarios_lista'),
    path('usuarios/crear/', UsuarioCreateView.as_view(), name='usuarios_crear'),
    path('usuarios/<int:pk>/editar/', UsuarioUpdateView.as_view(), name='usuarios_editar'),
    path('usuarios/<int:pk>/eliminar/', UsuarioDeleteView.as_view(), name='usuarios_eliminar'),

    path('carreras/', CarreraListView.as_view(), name='carreras_lista'),
    path('carreras/<int:pk>/', CarreraDetailView.as_view(), name='carreras_detalle'),
    path('carreras/crear/', CarreraCreateView.as_view(), name='carreras_crear'),
    path('carreras/<int:pk>/editar/', CarreraUpdateView.as_view(), name='carreras_editar'),
    path('carreras/<int:pk>/eliminar/', CarreraDeleteView.as_view(), name='carreras_eliminar'),

    path('materias/', MateriaListView.as_view(), name='materias_lista'),
    path('materias/<int:pk>/', MateriaDetailView.as_view(), name='materias_detalle'),
    path('materias/crear/', MateriaCreateView.as_view(), name='materias_crear'),
    path('materias/<int:pk>/editar/', MateriaUpdateView.as_view(), name='materias_editar'),
    path('materias/<int:pk>/eliminar/', MateriaDeleteView.as_view(), name='materias_eliminar'),

    path('alumnos/', AlumnoListView.as_view(), name='alumnos_lista'),
    path('alumnos/<int:pk>/', AlumnoDetailView.as_view(), name='alumnos_detalle'),
    path('alumnos/crear/', AlumnoCreateView.as_view(), name='alumnos_crear'),
    path('alumnos/<int:pk>/editar/', AlumnoUpdateView.as_view(), name='alumnos_editar'),
    path('alumnos/<int:pk>/eliminar/', AlumnoDeleteView.as_view(), name='alumnos_eliminar'),

    path('inscripciones/', InscripcionListView.as_view(), name='inscripciones_lista'),
    path('inscripciones/crear/', InscripcionCreateView.as_view(), name='inscripciones_crear'),
    path('inscripciones/<int:pk>/eliminar/', InscripcionDeleteView.as_view(), name='inscripciones_eliminar'),
]
