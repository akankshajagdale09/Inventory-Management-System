from django import forms
from .models import Product


class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = [
            'name',
            'product_code',
            'category',
            'category_relation',
            'supplier',
            'price',
            'quantity',
            'description'
        ]