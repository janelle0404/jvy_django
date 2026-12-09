from django import forms
from .models import Teacher


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['teacher_id', 'name', 'age', 'email', 'department', 'specialization']

    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 18 or age > 80:
            raise forms.ValidationError("Age must be between 18 and 80.")
        return age

    def clean_teacher_id(self):
        teacher_id = self.cleaned_data['teacher_id']
        existing = Teacher.objects.filter(teacher_id=teacher_id)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise forms.ValidationError("This teacher ID is already registered.")
        return teacher_id