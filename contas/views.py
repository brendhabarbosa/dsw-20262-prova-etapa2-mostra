from .forms import CustomUserCreationForm
from django.views.generic import CreateView

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse("contas:login")
