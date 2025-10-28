from django.shortcuts import render
from .forms import UserForm
from .models import Worker

# Create your views here.
def main_page(request):
    error = ''
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            print(f'Вы зарегестрировались как {Worker.objects.get()}')
        else:
            error = 'Form is invalid'

    form = UserForm()

    data = {
        'form': form,
        'error': error
    }

    return render(request, 'index.html', context=data)