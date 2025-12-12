from django.contrib import admin
from .models import Animal, Owner, Disease, VetPassport


admin.site.register(Animal)
admin.site.register(Owner)
admin.site.register(Disease)
admin.site.register(VetPassport)
