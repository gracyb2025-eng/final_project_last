from django.db import models

class Stock(models.Model):
    ITEM_NAME_CHOICES = [
        ('Cement', 'Cement'),
        ('Iron Bar', 'Iron Bar'),
        ('Nails', 'Nails'),
        ('Roofing Nails (5kg)', 'Roofing Nails (5kg)'),
        ('Wheelbarrow', 'Wheelbarrow'),
        ('Wire Mesh', 'Wire Mesh'),
        ('Barbed Wire', 'Barbed Wire'),
        ('Iron Sheets', 'Iron Sheets'),
    ]

    SPECIFICATION_CHOICES = [
        ('CEM II/N', 'CEM II/N'),
        ('CEM III/N', 'CEM III/N'),
        ('10mm', '10mm'),
        ('12mm', '12mm'),
        ('16mm', '16mm'),
        ('1 inch', '1 inch'),
        ('3 inch', '3 inch'),
        ('4 inch', '4 inch'),
        ('5 inch', '5 inch'),
        ('Roofing Nails 5kg', 'Roofing Nails 5kg'),
        ('Wheelbarrow', 'Wheelbarrow'),
        ('Wire Mesh', 'Wire Mesh'),
        ('High Tensile', 'High Tensile'),
        ('Low Tensile', 'Low Tensile'),
        ('Gauge 28', 'Gauge 28'),
        ('Gauge 30', 'Gauge 30'),
        ('Gauge 32', 'Gauge 32'),
    ]

    PAYMENT_CHOICES = [
        ('Cash', 'Cash'),
        ('Credit', 'Credit'),
        ('Mobile', 'Mobile Money'),
    ]

    item_name = models.CharField(max_length=50, choices=ITEM_NAME_CHOICES)
    quantity = models.IntegerField(null=True, blank=True)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(null=True, blank=True)
    specification = models.CharField(max_length=100, blank=True, choices=SPECIFICATION_CHOICES)
    payment = models.CharField(max_length=20, choices=PAYMENT_CHOICES)

    def __str__(self):
        return self.item_name


class Sales(models.Model):
   ITEM_CHOICES = [
       ('Cement', 'Cement'),
        ('Iron Bar', 'Iron Bar'),
        ('Nails', 'Nails'),
        ('Roofing Nails (5kg)', 'Roofing Nails (5kg)'),
        ('Wheelbarrow', 'Wheelbarrow'),
        ('Wire Mesh', 'Wire Mesh'),
        ('Barbed Wire', 'Barbed Wire'),
        ('Iron Sheets', 'Iron Sheets'),
   ]

   SPECIFICATION_CHOICES = [
        ('CEM II/N', 'CEM II/N'),
        ('CEM III/N', 'CEM III/N'),
        ('10mm', '10mm'),
        ('12mm', '12mm'),
        ('16mm', '16mm'),
        ('1 inch', '1 inch'),
        ('3 inch', '3 inch'),
        ('4 inch', '4 inch'),
        ('5 inch', '5 inch'),
        ('Roofing Nails 5kg', 'Roofing Nails 5kg'),
        ('Wheelbarrow', 'Wheelbarrow'),
        ('Wire Mesh', 'Wire Mesh'),
        ('High Tensile', 'High Tensile'),
        ('Low Tensile', 'Low Tensile'),
        ('Gauge 28', 'Gauge 28'),
        ('Gauge 30', 'Gauge 30'),
        ('Gauge 32', 'Gauge 32'),
   ]

   PAYMENT_CHOICES = [
       ('Cash', 'Cash'),
       ('Credit', 'Credit'),
       ('Mobile', 'Mobile Money'),
   ]
   item = models.CharField(max_length=50, choices=ITEM_CHOICES)
   qty = models.IntegerField(null=True, blank=True)
   contact = models.CharField(max_length=15, unique=True)
   price = models.DecimalField(max_digits=10, decimal_places=2)
   date = models.DateField(null=True, blank=True)
   specification = models.CharField(max_length=100, blank=True, choices=SPECIFICATION_CHOICES)
   payment = models.CharField(max_length=20, choices=PAYMENT_CHOICES)
   customer_name = models.CharField(max_length=50)
   def __str__(self):
        return f"{self.customer_name} - {self.item}"   