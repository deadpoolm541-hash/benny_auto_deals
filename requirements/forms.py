from django import forms
from .models import Customer, Requirement

class RequirementForm(forms.ModelForm):
    customer_name = forms.CharField(max_length=100, label="Customer Name")
    customer_phone = forms.CharField(max_length=20, label="Customer Phone")

    class Meta:
        model = Requirement
        fields = [
            'brand', 'model', 'year', 'budget_min', 'budget_max', 
            'fuel', 'transmission', 'notes', 'status'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
            if field_name == 'notes':
                field.widget.attrs['rows'] = 3
