from django import forms
from .models import Student
from django.forms import modelformset_factory

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

StudentFormSet = modelformset_factory(Student, form=StudentForm, extra=10)  # You can increase `extra`

