from django.contrib import admin

# Register your models here.
from .models import projects_table, certificate_table

# Register your models here to make them visible in the admin panel
admin.site.register(projects_table)
admin.site.register(certificate_table)