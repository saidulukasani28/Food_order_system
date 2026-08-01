from django.db import models
from django.core.validators import RegexValidator
# Create your models here.


class Food(models.Model):
    Item_name = models.CharField(max_length=100)
    Price = models.IntegerField()
    Description = models.CharField(max_length=300)
    Image = models.ImageField(upload_to='images/')
    Available = models.BooleanField(default=True)


    def __str__(self):
        return self.Item_name



class Order(models.Model):

    phone_validator = RegexValidator(
    regex=r'^\d{10}$',
    message='Phone number must be exactly 10 digits.'
)

    coustomer_name = models.CharField(max_length=100, default='Sai',)
    phone_number = models.CharField(
        max_length=10,
        validators=[phone_validator],
        default='1234567890'
    )
    total_ammount = models.DecimalField(max_digits=10, decimal_places=2)
   
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id}"


class OrderItem(models.Model):

    order = models.ForeignKey(
            Order,
            on_delete=models.CASCADE,
            related_name='items'
        )

    food = models.ForeignKey(
        Food,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return self.food.Item_name