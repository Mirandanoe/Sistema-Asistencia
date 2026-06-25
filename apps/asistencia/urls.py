
from django.urls import path
from .views import AsistenciaCreateView, AsistenciaListView, AsistenciaUpdateView, AsistenciaDeleteView

app_name = 'asistencia'
urlpatterns = [
    path('list/', AsistenciaListView.as_view(), name='asistencia_list'),
    path('create/', AsistenciaCreateView.as_view(), name='asistencia_create'),
    path('update/<int:pk>/', AsistenciaUpdateView.as_view(), name='asistencia_update'),
    path('delete/<int:pk>/', AsistenciaDeleteView.as_view(), name='asistencia_delete'),
]