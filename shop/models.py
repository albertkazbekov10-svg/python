from django.db import models




# Create your models here.


class Category(models.Model):
    cotegory_name = models.CharField(max_length=50)
    

    def __str__(self):
        return self.cotegory_name


class Product(models.Model):
    product = models.CharField(max_length=250,
                               verbose_name='name:')
    category = models.ForeignKey(Category,
                                 on_delete=models.CASCADE)
    price = models.PositiveIntegerField()
    color = models.CharField(max_length=30)
    size = models.CharField(max_length=10)
    images = models.ImageField(upload_to='images/')
    desc = models.TextField

    def __str__(self):
        return self.product

