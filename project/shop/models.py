from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
class product(models.Model):
    product_name = models.CharField(max_length=50)
    product_desc = models.CharField(max_length=300)
    price = models.FloatField()
    Expery_year = models.IntegerField()