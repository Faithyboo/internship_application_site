from django import forms
from .models import Application

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = [
            'full_name', 'gender', 'date_of_birth', 'school_name', 'level_of_study',
            'field_of_study', 'internship_domain', 'start_date', 'end_date',
            'reason_for_applying', 'cv', 'recommendation_letter'
        ]
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }