from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['student_id', 'name', 'age', 'email', 'course', 'year_level']

    def clean_year_level(self):
        year_level = self.cleaned_data['year_level']
        if year_level < 1 or year_level > 4:
            raise forms.ValidationError("Year level must be between 1 and 4.")
        return year_level

    def clean_student_id(self):
        student_id = self.cleaned_data['student_id']
        existing = Student.objects.filter(student_id=student_id)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise forms.ValidationError("This student ID is already registered.")
        return student_id