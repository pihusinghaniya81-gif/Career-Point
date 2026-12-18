from django.contrib import admin
from .models import signup, PostAJob, ApplyJob

# Register your models here.

admin.site.register(signup)
admin.site.register(PostAJob)
admin.site.register(ApplyJob)

