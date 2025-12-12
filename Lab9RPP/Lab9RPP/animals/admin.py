from django.contrib import admin
from .models import Animal, Breed, Owner, Species

admin.site.register(Animal)
admin.site.register(Breed)
admin.site.register(Owner)
admin.site.register(Species)
