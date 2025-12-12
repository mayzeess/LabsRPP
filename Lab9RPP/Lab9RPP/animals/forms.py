from .models import Animal
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class SignUpForm(forms.ModelForm):
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('username', 'password')

    def clean_password(self):
        # Можно добавить валидацию пароля по желанию, сейчас просто возвращаем
        return self.cleaned_data['password']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

class AnimalForm(forms.ModelForm):
    class Meta:
        model = Animal
        fields = ['name', 'age', 'breed', 'owner', 'species']
        labels = {
            'name': 'Имя',
            'age': 'Возраст',
            'breed': 'Порода',
            'owner': 'Хозяин',
            'species': 'Вид',
        }
