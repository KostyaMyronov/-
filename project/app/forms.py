from django.forms.widgets import TextInput
from .models import Worker
from django.forms import ModelForm

class UserForm(ModelForm):
    class Meta:
        model = Worker
        fields = ['name', 'password', 'role']

        widgets = {
            'name': TextInput(),
            'password': TextInput(),
            'role': TextInput(),

        }