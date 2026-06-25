from django.shortcuts import render

from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Asistencia

class AsistenciaListView(ListView):
    model = Asistencia
    template_name = 'asistencia/list.html'
    context_object_name = 'asistencias'  

class AsistenciaCreateView(CreateView):
    model = Asistencia
    fields = '__all__'
    template_name = 'asistencia/create.html'
    success_url = reverse_lazy('asistencia:asistencia_list')

class AsistenciaUpdateView(UpdateView):
    model = Asistencia
    fields = '__all__'
    template_name = 'asistencia/update.html'
    success_url = reverse_lazy('asistencia:asistencia_list')

class AsistenciaDeleteView(DeleteView):
    model = Asistencia
    fields = '__all__'
    template_name = 'asistencia/delete.html'
    success_url = reverse_lazy('asistencia:asistencia_list')