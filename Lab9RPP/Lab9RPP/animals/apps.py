from django.apps import AppConfig

class AnimalsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'animals'

    def ready(self):
        from django.db.models.signals import post_migrate
        from django.contrib.auth.models import Group, Permission
        from django.contrib.contenttypes.models import ContentType
        from .models import Animal

        def create_groups(sender, **kwargs):
            content_type = ContentType.objects.get_for_model(Animal)

            admin_group, _ = Group.objects.get_or_create(name='Admin')
            user_group, _ = Group.objects.get_or_create(name='User')

            permissions = Permission.objects.filter(content_type=content_type)

            admin_group.permissions.set(permissions)

            allowed_user_perms = permissions.filter(codename__in=['change_animal'])
            user_group.permissions.set(allowed_user_perms)

        post_migrate.connect(create_groups, sender=self)