from django.shortcuts import render,redirect,get_object_or_404
from .forms import RatingForm,OrderForm,ProductExceptionForm
from .models import Restaurant,Sales,Rating,StaffRestro,Product
from django.utils import timezone
from django.db.models import Sum,Prefetch
from django.db import transaction
# Create your views here.

def email_user():
    print(f"Dear User, thanks for your purchase..")
def rate(request):
    restro = Restaurant.objects.all()[:5]
    return render(request,"index.html",{'restro':restro})

def order(request):
    if request.method == 'POST':
        form = ProductExceptionForm(request.POST)
        if(form.is_valid()):
            with transaction.atomic():
                product = Product.objects.select_for_update().get(id=form.cleaned_data['product'].pk) # this will lock the product for this transaction
                print(form.cleaned_data['product'].no_in_stock)
                order = form.save()
                order.product.no_in_stock -= order.no_of_items
                order.product.save()
            transaction.on_commit(email_user)
            return redirect('Orders')
        else:
            context = {'form':form}
            return render(request,"Orderform.html",context)
    form = ProductExceptionForm()
    context = {'form':form}
    return render(request,"Orderform.html",context)

def restro_details(request,pk):
    restro = get_object_or_404(Restaurant,pk=pk)
    return render(request,'restro-details.html',{'restro':restro})