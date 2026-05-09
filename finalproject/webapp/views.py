from django.shortcuts import render, redirect, get_object_or_404
from webapp.models import Stock, Sales
# Create your views here.
def stock_form(request):
    if request.method == 'POST':
        payload = request.POST
        sent_item_name = payload.get('item_name')
        sent_quantity = payload.get('quantity')
        sent_unit_price = payload.get('unit_price')
        sent_selling_price = payload.get('selling_price')
        sent_date = payload.get('date')
        sent_specification = payload.get('specification')
        sent_payment = payload.get('payment')

        new_stock = Stock()
        new_stock.item_name = sent_item_name
        new_stock.quantity = sent_quantity
        new_stock.unit_price = sent_unit_price
        new_stock.selling_price = sent_selling_price
        new_stock.date = sent_date
        new_stock.specification = sent_specification
        new_stock.payment = sent_payment
        new_stock.save()
    return render(request, 'stock_form.html')

def delete_stock(request, stock_id):
    stock = get_object_or_404(Stock, id=stock_id)
    if request.method == 'POST':
        stock.delete()
        return redirect('stock_form')
    return render(request, 'delete_stock.html', {'stock': stock})

def view_stock(request, stock_id):
    stock = get_object_or_404(Stock, id=stock_id)
    return render(request, 'view_stock.html', {'stock': stock})

def edit_stock(request, stock_id):
    
    if request.method == 'POST':
        stock = get_object_or_404(Stock, id=stock_id)
        payload = request.POST
        sent_item_name = payload.get('item_name')
        sent_quantity = payload.get('quantity')
        sent_unit_price = payload.get('unit_price')
        sent_selling_price = payload.get('selling_price')
        sent_date = payload.get('date')
        sent_specification = payload.get('specification')
        sent_payment = payload.get('payment')

        new_stock = Stock()
        new_stock.item_name = sent_item_name
        new_stock.quantity = sent_quantity
        new_stock.unit_price = sent_unit_price
        new_stock.selling_price = sent_selling_price
        new_stock.date = sent_date
        new_stock.specification = sent_specification
        new_stock.payment = sent_payment
        new_stock.save()
        # stock.item_name = request.POST.get('item_name')
        # stock.quantity = request.POST.get('quantity')
        # stock.unit_price = request.POST.get('unit_price')
        # stock.selling_price = request.POST.get('selling_price')
        # stock.date = request.POST.get('date')
        # stock.specification = request.POST.get('specification')
        # stock.payment = request.POST.get('payment')
        
        # stock.save()
        return redirect('stock_form')
    return render(request, 'edit_stock.html', {'stock': stock})   


def sales_form(request):
    if request.method == 'POST':
        payload = request.POST
        sent_item = payload.get('item')
        sent_qty = payload.get('qty')
        sent_contact = payload.get('contact')
        sent_price = payload.get('price')
        sent_date = payload.get('date')
        sent_specification = payload.get('specification')
        sent_payment = payload.get('payment')
        sent_customer_name= payload.get('customer_name')

        new_sales = Sales()
        new_sales.item = sent_item
        new_sales.qty = sent_qty
        new_sales.contact = sent_contact
        new_sales.price = sent_price
        new_sales.date = sent_date
        new_sales.specification = sent_specification
        new_sales.payment = sent_payment
        new_sales.customer_name = sent_customer_name
        new_sales.save()

    return render(request, 'sales_form.html')