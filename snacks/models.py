from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Snack(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    description = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='snacks/', null=True, blank=True)
    
    def __str__(self):
        return self.name
    

class Order(models.Model):
    STATUS_CHOICES = (
        ('Pending','Preparing in the Kitchen'),
        ('Ready','Ready to Collect'),
        ('Completed', 'Delivered to Customer'),
    )
    token_number = models.IntegerField(unique=True)
    order_details = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Token #{self.token_number} - { self.order_details}"





