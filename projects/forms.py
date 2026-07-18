from django import forms
from . import models

attrs={'class':'form-control'}

class CreateProjectForm(forms.ModelForm):
    class Meta:
        model=models.Project
        fields=['title','description','category']
        widgets={
            'title':forms.TextInput(attrs=attrs),
            'description': forms.Textarea(attrs=attrs),
            'category': forms.Select(attrs=attrs),
        }

class UpdateProjectForm(forms.ModelForm):
    class Meta:
        model=models.Project
        fields=['title','description','category','statues']
        widgets={
            'title':forms.TextInput(attrs=attrs),
            'description': forms.Textarea(attrs=attrs),
            'category': forms.Select(attrs=attrs),
            'statues': forms.Select(attrs=attrs),
        }