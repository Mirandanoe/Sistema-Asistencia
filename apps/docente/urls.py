
from django.urls import path
from .views import DocenteListView, DocenteCreateView, DocenteUpdateView, DocenteDeleteView

app_name = 'docente'
urlpatterns = [
    path('list/', DocenteListView.as_view(), name='docente_list'),
    path('create/', DocenteCreateView.as_view(), name='docente_create'),
    path('delete/<int:pk>/', DocenteDeleteView.as_view(), name='docente_delete'),
    path('update/<int:pk>/', DocenteUpdateView.as_view(), name='docente_update')
]