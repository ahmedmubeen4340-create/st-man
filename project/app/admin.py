from django.contrib import admin
from app.models import Student

# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display=["id","name","age","phone","email","course","about"]
admin.site.register(Student,StudentAdmin)


