
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.http import HttpResponse
from openpyxl import Workbook
from .models import Product, StockMovement
from .forms import ProductForm
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO


def home(request):
    products = Product.objects.all()

    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm()

    total_products = products.count()
    total_stock = sum(product.quantity for product in products)
    low_stock = products.filter(quantity__lt=10).count()
    low_stock_products = products.filter(quantity__lt=10)

    context = {
        'products': products,
        'total_products': total_products,
        'total_stock': total_stock,
        'low_stock': low_stock,
        'low_stock_products': low_stock_products,
        'form': form,
    }

    return render(request, 'inventory/dashboard.html', context)


def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm(instance=product)

    return render(request, 'inventory/edit_product.html', {
        'form': form
    })


@require_POST
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    return redirect('home')


def stock_movement_history(request):
    movements = StockMovement.objects.all().order_by('-created_at')

    return render(request, 'inventory/stock_movement_history.html', {
        'movements': movements
    })


def export_excel(request):
    products = Product.objects.all()

    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Inventory Report"

    worksheet.append([
        "Product Name",
        "Product Code",
        "Category",
        "Price",
        "Quantity",
        "Stock Value"
    ])

    for product in products:
        stock_value = product.price * product.quantity

        worksheet.append([
            product.name,
            product.product_code,
            product.category,
            float(product.price),
            product.quantity,
            float(stock_value)
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = 'attachment; filename="inventory_report.xlsx"'

    workbook.save(response)

    return response

def reports(request):
    products = Product.objects.all()

    total_products = products.count()

    total_stock = sum(product.quantity for product in products)

    low_stock = products.filter(quantity__lt=10).count()

    total_stock_value = sum(
        product.price * product.quantity
        for product in products
    )

    for product in products:
        product.stock_value = product.price * product.quantity

    context = {
        'products': products,
        'total_products': total_products,
        'total_stock': total_stock,
        'low_stock': low_stock,
        'total_stock_value': total_stock_value,
    }

    return render(request, 'inventory/reports.html', context)

def export_pdf(request):
    products = Product.objects.all()

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()
    elements = []

    elements.append(
        Paragraph("Inventory Management Report", styles['Title'])
    )

    elements.append(Spacer(1, 20))

    total_products = products.count()
    total_stock = sum(p.quantity for p in products)
    total_stock_value = sum(p.price * p.quantity for p in products)

    elements.append(
        Paragraph(f"Total Products: {total_products}", styles['Normal'])
    )

    elements.append(
        Paragraph(f"Total Stock Quantity: {total_stock}", styles['Normal'])
    )

    elements.append(
        Paragraph(f"Total Stock Value: Rs. {total_stock_value}", styles['Normal'])
    )

    elements.append(Spacer(1, 20))

    data = [
        ["Product Name", "Code", "Category", "Price", "Quantity", "Stock Value"]
    ]

    for product in products:
        data.append([
            product.name,
            product.product_code,
            product.category,
            str(product.price),
            str(product.quantity),
            str(product.price * product.quantity)
        ])

    table = Table(data, repeatRows=1)

    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('PADDING', (0, 0), (-1, -1), 6),
    ]))

    elements.append(table)

    document.build(elements)

    buffer.seek(0)

    response = HttpResponse(
        buffer.getvalue(),
        content_type='application/pdf'
    )

    response['Content-Disposition'] = 'attachment; filename="inventory_report.pdf"'

    return response