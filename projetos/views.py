from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Projeto
from django.urls import reverse, reverse_lazy
from .forms import ProjetoForm


#class IntegranteFormSetMixin:

class ProjetoListView(ListView):
    model = Projeto
    template_name = "projetos/index.html"
    conext_object_name = "projetos"


class ProjetoDetailView(DetailView):
    model = Projeto 
    template_name = "projetos/projeto_detail.html"
    def get_absolute_url(self):
        return reverse("projetos:detail", kwargs={"pk": self.pk})

class ProjetoCreateView(LoginRequiredMixin, CreateView):
    model = Projeto 
    form_class = ProjetoForm
    template_name = "projetos/projeto_form.html"
    def get_absolute_url(self):
        return reverse("projetos:detail", kwargs={"pk": self.pk})


class ProjetoUpdateView(LoginRequiredMixin, UpdateView):
    model = Projeto 
    form_class = ProjetoForm
    template_name = "projetos/projeto_form.html"
    def get_absolute_url(self):
        return reverse("projetos:detail", kwargs={"pk": self.pk})

class ProjetoDeleteView(LoginRequiredMixin, DeleteView):
    model = Projeto 
    template_name = "projetos/projeto_confirm_delete.html"
    success_url = reverse("projetos:index")
