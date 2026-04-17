from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import Task

# Vue pour afficher la liste des tâches
class TaskList(ListView):
    model = Task
    context_object_name = 'tasks'
    template_name = 'tasks/task_list.html'

# Vue pour créer une nouvelle tâche
class TaskCreate(CreateView):
    model = Task
    fields = ['title', 'description', 'completed']
    success_url = reverse_lazy('tasks') # Redirige vers la liste une fois créé