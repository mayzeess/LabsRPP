from django.shortcuts import render, get_object_or_404, redirect
from .models import Animal
from django.contrib.auth.decorators import login_required
from .forms import AnimalForm, SignUpForm
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('animal_list')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})


def animal_list(request):
    animals = Animal.objects.all()
    return render(request, 'animals/animal_list.html', {'animals': animals})

@login_required
def animal_create(request):
    if request.method == 'POST':
        form = AnimalForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('animal_list')
    else:
        form = AnimalForm()
    return render(request, 'animals/animal_form.html', {'form': form})


@login_required
def animal_update(request, pk):
    animal = get_object_or_404(Animal, pk=pk)

    if not (request.user == animal.owner or request.user.is_superuser):
        return redirect('animal_list')

    if request.method == 'POST':
        form = AnimalForm(request.POST, instance=animal)
        if form.is_valid():
            form.save()
            return redirect('animal_list')
    else:
        form = AnimalForm(instance=animal)
    return render(request, 'animals/animal_form.html', {'form': form})

@login_required
def animal_delete(request, pk):
    animal = get_object_or_404(Animal, pk=pk)

    if not (request.user == animal.owner or request.user.is_superuser):
        return redirect('animal_list')

    animal.delete()
    return redirect('animal_list')