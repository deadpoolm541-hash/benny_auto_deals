from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.phone}"

class Requirement(models.Model):
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Fulfilled', 'Fulfilled'),
        ('Not Interested', 'Not Interested'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='requirements')
    brand = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    year = models.IntegerField(null=True, blank=True)
    budget_min = models.IntegerField(null=True, blank=True)
    budget_max = models.IntegerField(null=True, blank=True)
    fuel = models.CharField(max_length=20, blank=True)
    transmission = models.CharField(max_length=20, blank=True)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')

    def __str__(self):
        return f"{self.brand} {self.model} for {self.customer.name}"
