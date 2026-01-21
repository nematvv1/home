from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)
from django.urls import reverse_lazy
from .models import Home

class HomeListView(ListView):
    model = Home
    template_name = 'home/home_list.html'
    context_object_name = 'homes'


class HomeDetailView(DetailView):
    model = Home
    template_name = 'home/home_detial.html'


class HomeCreateView(CreateView):
    model = Home
    fields = ['title', 'price', 'rooms', 'address', 'description']
    template_name = 'home/home_form.html'
    success_url = reverse_lazy('home_list')


class HomeUpdateView(UpdateView):
    model = Home
    fields = ['title', 'price', 'rooms', 'address', 'description']
    template_name = 'home/home_form.html'
    success_url = reverse_lazy('home_list')


class HomeDeleteView(DeleteView):
    model = Home
    template_name = 'home/home_confirm_delete.html'
    success_url = reverse_lazy('home_list')
