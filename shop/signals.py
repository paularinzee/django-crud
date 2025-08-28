from django.db.models.signals import post_migrate
from django.contrib.auth.models import Group, Permission
from django.apps import apps
from django.dispatch import receiver

@receiver(post_migrate)
def create_default_roles(sender, **kwargs):
    if sender.name != "shop":  # replace with your app name
        return

    Product = apps.get_model("shop", "Product")
    content_type = apps.get_model("contenttypes", "ContentType").objects.get_for_model(Product)

    roles = {
        "Admin": ["add_product", "change_product", "delete_product", "view_product"],
        "Manager": ["add_product", "change_product", "view_product"],
        "Customer": ["view_product"],
    }

    for role_name, perm_codenames in roles.items():
        group, _ = Group.objects.get_or_create(name=role_name)
        for codename in perm_codenames:
            try:
                perm = Permission.objects.get(codename=codename, content_type=content_type)
                group.permissions.add(perm)
            except Permission.DoesNotExist:
                continue
