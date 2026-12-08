from django import forms
from accounts.models import Application
class applyform(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['Resume', 'cover_letter']