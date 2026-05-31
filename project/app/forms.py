from django import forms 
from app.models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=["id","name","age","phone","email","course","about"]
        
        