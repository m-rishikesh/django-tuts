from django import forms
from django.core.validators import MinValueValidator,MaxValueValidator
from .models import Restaurant,Order

class RatingForm(forms.ModelForm):
    
    class Meta:
        model = Restaurant
        fields = ("name",)

class OrderForm(forms.ModelForm):
    
    class Meta:
        model = Order
        fields = ("product","no_of_items") 

class ProductException(Exception):
    pass

class ProductExceptionForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ("product","no_of_items")
    
    def save(self,commit=True):
        order = super().save(commit=False)
        if order.product.no_in_stock < order.no_of_items:
            raise ProductException(f"not enough items in stock for orders - {order.product}")
        if commit:
            order.save()
        return order
    

