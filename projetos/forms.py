from django import forms
from django.core.exceptions import NON_FIELD_ERRORS
from .models import Integrante, Projeto
from django.forms.models import ModelForm, inlineformset_factory

class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = ["titulo", "resumo", "area", "orientador", "coorientador", "banner"]
        error_messages = {
            NON_FIELD_ERRORS: {
                "titulo": "O título não pode ser escrito todo em letras maiúsculas.",
            }
        }

#IntegranteFormSet = inlineformset_factory(parent_model = ModelForm, model = Integrante, fields=("nome", "matricula"), extra=2, min_num=1)