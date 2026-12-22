
from django.contrib import admin
from .models import Product, Category, Supplier, StockMovement, PurchaseOrder, SalesOrder


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'product_code', 'category', 'category_relation', 'supplier', 'price', 'quantity')
    search_fields = ('name', 'product_code', 'category')
    list_filter = ('category', 'category_relation', 'supplier')


admin.site.register(Category)
admin.site.register(Supplier)
admin.site.register(StockMovement)


@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display = ('product', 'supplier', 'quantity', 'unit_price', 'status', 'order_date', 'expected_delivery')
    list_filter = ('status', 'supplier', 'order_date')
    search_fields = ('product__name', 'supplier__name')
    list_editable = ('status',)


@admin.register(SalesOrder)
class SalesOrderAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'unit_price', 'status', 'order_date')
    list_filter = ('status', 'order_date')
    search_fields = ('product__name',)

    def get_readonly_fields(self, request, obj=None):
        if obj and obj.status == 'COMPLETED':
            return ('product', 'quantity', 'unit_price', 'status')
        return ()
