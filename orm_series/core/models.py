from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator,MaxValueValidator
from django.core.exceptions import ValidationError
from django.db.models.functions import Lower
from django.contrib.contenttypes.fields import GenericForeignKey,GenericRelation
from django.contrib.contenttypes.models import ContentType
from django.db.models import Q,Case,When,Value
from django.utils import timezone
from datetime import date
from django.urls import reverse
# Create your models here.
#resturant
#user
#rating

#admin-username = rishikesh
#admin-password = admin

def restaurant_must_start_with_a(value):
    if not value.startswith('a'):
        raise ValidationError("restaurant_must_start_with_a")

class Restaurant(models.Model):
    class FoodTypes(models.TextChoices):
        INDIAN = 'IN','Indian'
        CHINESE = 'CH','Chinese'
        ITALIAN = 'IT','Italian'
        GREEK = 'GK','Greek'
        MEXICAN = 'MX','Mexican'
        FASTFOOD = 'FF','Fast Food'
        OTHER = 'OT',"Other"

    name = models.CharField(max_length=50,validators=[restaurant_must_start_with_a])
    website = models.URLField(max_length=200,default='')
    date_opened = models.DateField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    restuarant_type = models.CharField(max_length=2,choices=FoodTypes.choices)
    comment = GenericRelation("Comment",related_query_name='restaurant')
    nickname = models.CharField( max_length=50,default='')
    capacity = models.PositiveSmallIntegerField(null=True,blank=True)

    @property
    def restro_name(self):
        return self.nickname or self.name
    
    @property
    def was_opened_same_year(self) -> bool:
        currentyear = timezone.now().year
        return self.date_opened.year == currentyear
    
    def is_opened_after(self,date:date) -> bool:
        return self.date_opened > date
    
    def get_absolute_url(self):
        return reverse('restro-details', kwargs={"pk": self.pk})
    
    
    class Meta:
        ordering = [Lower('name'), 'date_opened']
        constraints = [
            models.CheckConstraint(
                name="latitude_constraints_hit",
                check=Q(latitude__gte=-90,latitude__lte=90),
                violation_error_message="latitude_constraints_hit"
            ),
            models.CheckConstraint(
                name="longitude_constraints_hit",
                check=Q(latitude__gte=-180,latitude__lte=180),
                violation_error_message="longitude_constraints_hit"
            ),
        ]

    def __str__(self):
        return self.name

class Staff(models.Model):
    name = models.CharField(max_length=50)
    restaurant = models.ManyToManyField(Restaurant,through='StaffRestro')

    def __str__(self):
        return self.name
    
class StaffRestro(models.Model):
    staff = models.ForeignKey(Staff,on_delete=models.CASCADE)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    salary = models.FloatField(null=True)

class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE , related_name='userrated')
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE,related_name='ratedrestaurant')
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),MaxValueValidator(5)])
    comment = GenericRelation("Comment")

    class Meta:
        constraints = [
            models.CheckConstraint(
                name='rating_value_valid',
                check = Q(rating__gte=1,rating__lte=5),
                violation_error_message="values between 1 and 5"
            )
        ]

    def __str__(self):
        return f"Rating: {self.rating}"
    
class Sales(models.Model):
    restaurant = models.ForeignKey("Restaurant", on_delete=models.SET_NULL,null=True,related_name='sales')
    income = models.DecimalField(max_digits=5, decimal_places=2)
    expenditure = models.DecimalField(max_digits=5, decimal_places=2,null=True)
    datetime = models.DateTimeField()
    profit = models.GeneratedField(
        expression = models.F("income") - models.F("expenditure"),
        output_field = models.DecimalField(max_digits=5, decimal_places=2),
        db_persist = True
    )
    suggested_tip = models.GeneratedField(
        expression = Case(
            When(income__gte=10,then=models.F('income')*0.2),
            default=Value(0),
            output_field=models.DecimalField(max_digits=5, decimal_places=2)
        ),
        output_field=models.DecimalField(max_digits=5, decimal_places=2),
        db_persist = True
    )

    def __str__(self):
        return f"SalesIncome {self.income}"
    
    
class Product(models.Model):
    name = models.CharField(max_length=50)
    no_in_stock = models.PositiveSmallIntegerField()

    def __str__(self):
        return self.name
    
class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    no_of_items = models.PositiveSmallIntegerField()

    def __str__(self):
        return f"{self.no_of_items} x {self.product.name}"
    
class Comment(models.Model):
    text = models.TextField();
    content_type = models.ForeignKey(ContentType,on_delete=models.CASCADE)
    object_id = models.PositiveSmallIntegerField()
    content_object = GenericForeignKey('content_type','object_id')

    def __str__(self):
        return self.text
    
class TaskOptions(models.IntegerChoices):
    TODO = 1
    INPROGRESS = 2
    COMPLETED = 3

class Task(models.Model):
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.IntegerField(choices=TaskOptions.choices)

    def __str__(self):
        return self.name
    
class InProgressModel(Task):
    class Meta:
        proxy = True
    class Manager(models.Manager):
        def get_queryset(self) -> models.QuerySet:
            return super().get_queryset().filter(status=TaskOptions.INPROGRESS)

    objects = Manager()