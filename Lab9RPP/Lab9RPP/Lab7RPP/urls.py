from django.urls import path, include
from django.contrib import admin
from django.contrib.auth import views as auth_views
from animals import views as animal_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('animals.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html', redirect_authenticated_user=True), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='animal_list'), name='logout'),
    path('signup/', animal_views.signup, name='signup'),
]
