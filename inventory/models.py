
from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    product_code = models.CharField(max_length=50, unique=True)
    category = models.CharField(max_length=100)

    category_relation = models.ForeignKey(
        'Category',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    supplier = models.ForeignKey(
        'Supplier',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Supplier(models.Model):
    name = models.CharField(max_length=100)
    contact_person = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.name


class StockMovement(models.Model):
    MOVEMENT_CHOICES = [
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
        ('ADJUSTMENT', 'Adjustment'),
    ]

    product = models.ForeignKey(
        'Product',
        on_delete=models.CASCADE
    )

    movement_type = models.CharField(
        max_length=20,
        choices=MOVEMENT_CHOICES
    )

    quantity = models.PositiveIntegerField()
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.pk:
            if self.movement_type == 'IN':
                self.product.quantity += self.quantity

            elif self.movement_type == 'OUT':
                if self.product.quantity < self.quantity:
                    raise ValueError("Not enough stock available.")

                self.product.quantity -= self.quantity

            elif self.movement_type == 'ADJUSTMENT':
                self.product.quantity = self.quantity

            self.product.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product.name} - {self.movement_type}"



class PurchaseOrder(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('RECEIVED', 'Received'),
        ('CANCELLED', 'Cancelled'),
    ]

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField()

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    order_date = models.DateField(auto_now_add=True)

    expected_delivery = models.DateField(
        null=True,
        blank=True
    )

    def save(self, *args, **kwargs):
        if self.pk:
            old_order = PurchaseOrder.objects.get(pk=self.pk)

            if old_order.status != 'RECEIVED' and self.status == 'RECEIVED':
                self.product.quantity += self.quantity
                self.product.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"PO - {self.product.name} ({self.status})"



class SalesOrder(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField()

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    order_date = models.DateField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.pk:
            old_order = SalesOrder.objects.get(pk=self.pk)

            if old_order.status != 'COMPLETED' and self.status == 'COMPLETED':
                StockMovement.objects.create(
                    product=self.product,
                    movement_type='OUT',
                    quantity=self.quantity,
                    note='Sales Order completed'
                )

        super().save(*args, **kwargs)

    def __str__(self):
        return f"SO - {self.product.name} ({self.status})"


