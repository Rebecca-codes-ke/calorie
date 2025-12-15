from django import forms
from .models import FoodItem

class FoodItemForm(forms.ModelForm):
    class Meta:
        model = FoodItem
        fields = ['name', 'calories']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Food name', 'class': 'input'}),
            'calories': forms.NumberInput(attrs={'placeholder': 'Calories', 'class': 'input'}),
        }

def clean_calories(self):
    c = self.cleaned_data.get('calories')
    if c is None or c < 0:
        raise forms.ValidationError("Calories must be a positive number.")
    return c