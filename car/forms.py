from django import forms
from django.forms import Form

from car.models import Car


class CarForms(forms.ModelForm):
    class Meta:
        model=Car
        fields=[
            'title',
            'price',
            'model',
            'description',
        ]

class CarForm(Form):
    title=forms.CharField(max_length=200)
    description=forms.CharField()
    model=forms.CharField(max_length=200)
    price=forms.IntegerField()

    def save(self,**cleaned_data):
        title=self.cleaned_data.get('title')
        description=self.cleaned_data.get('description')
        model=self.cleaned_data.get('model')
        price=self.cleaned_data.get('price')
        return Car.objects.create(
            title=title,
            description=description,
            model=model,
            price=price
        )

