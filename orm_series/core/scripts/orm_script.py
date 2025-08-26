from core.models import Restaurant,Rating,Sales,Staff,StaffRestro,Product,Order,Comment
from django.contrib.auth.models import User
from django.utils import timezone
from django.db import connection
from django.db.models.functions import Upper,Length,Concat
from django.db.models import Count,Avg,Min,Max,Sum,CharField,Value,F,Q,Case,When,Subquery,OuterRef,Exists
from pprint import pprint
from django.db import transaction
import random,time
from django.contrib.contenttypes.models import ContentType
def run():

    # querylist is a lazy list means "Restaurant.objects.all()" this will not hit the db to fetch the rows from db untill we print or do some operations on that querylist.

    # restaurants = Restaurant.objects.first() #queries the db for fetch all the rows from restaurant table.

    # restaurant = Restaurant.objects.all()[0]
    # print(restaurant)
    # print(Rating.objects.exclude(rating__gt=4))

    # restaurant = Restaurant.objects.first();
    # print(restaurant.name)
    # restaurant.name = "Peeky Restro"
    # restaurant.save()

    # print(Restaurant.objects.first().sales.all())

    # print(Restaurant.objects.filter(restuarant_type=Restaurant.FoodTypes.CHINESE,name__startswith="Ch")) we can give multiple arguments sepearated by comma that will acts as AND that joins the conditions during querying the db.

    mexican = Restaurant.FoodTypes.MEXICAN
    indian = Restaurant.FoodTypes.INDIAN
    chinese = Restaurant.FoodTypes.CHINESE
    res_type = [mexican,indian,chinese]

    # restaurant_found = Restaurant.objects.filter(restuarant_type__in=res_type)
    # sales = Sales.objects.filter(income__range=(50,60))
    # print([sale for sale in sales])
    # restaurant = Restaurant.objects.order_by(Lower('name')) # Lower() functions makes the ordering by making the text caseinsensitive.

    # we can defaultly define the order to a particular model using Meta class which returns the data on quering on that order fashion only.

    # restaurant = Restaurant.objects.order_by('date_opened')[0:5]
    # restaurant = Restaurant.objects.all()

    # restaurant = Restaurant.objects.latest('date_opened') # earliest & latest used with models having the date field.

    # ratings = Rating.objects.filter(restaurant__name__startswith='C')
    # print(ratings)

    # pprint(connection.queries)

    # staff,created = Staff.objects.get_or_create(name="Jhon Wick")
    # print(staff.restaurant.count())
    # staff.restaurant.add(Restaurant.objects.first())
    # staff.restaurant.remove(Restaurant.objects.first())
    # staff.restaurant.set(Restaurant.objects.all()[:5])
    # staff.restaurant.clear()
    # staff.restaurant.set(Restaurant.objects.all()[:5]) 
    # chinese_restro = staff.restaurant.filter(restuarant_type=Restaurant.FoodTypes.CHINESE)

    # print(chinese_restro)
    # staff.restaurant.clear()
    # staff.restaurant.set(Restaurant.objects.all()[:10],through_defaults={'salary':random.randint(30_000,50_000)})

    # restaurant = Restaurant.objects.values(upper_case = Upper('name')).all()
    # print(restaurant)
    # IT = Restaurant.FoodTypes.ITALIAN
    # ratings = Rating.objects.filter(restaurant__restuarant_type=IT).values('rating','restaurant__name') # values() returns dictionary.
    # print(ratings)

    # restaurant = Restaurant.objects.values_list('name','date_opened') #values_list() returns tuples
    # restaurant = Restaurant.objects.values_list('name',flat=True) # flat returns list of values instead of tuples when we have only one field here we have 'name' as one field.
    # print(restaurant)
    # print(restaurant[0][1])


    #Aggregration
    # one_month_ago = timezone.now() - timezone.timedelta(days=31)
    # sales_one_month = Sales.objects.filter(datetime__gte=one_month_ago)
    # sales = sales_one_month.aggregate(
    #     Avg('income'),
    #     Min('income'),
    #     Max('income'),
    #     Sum('income'),
    # )
    # print(sales)

    #Annotate
    # restaurant = Restaurant.objects.annotate(total_length=Length('name')).filter(total_length__gt=10)
    # print(restaurant.values('name','total_length'))

    # concat = Concat('name',Value(' [ Rating: '),Avg('ratedrestaurant__rating'),Value(']'),output_field=CharField())
    # restuarant = Restaurant.objects.annotate(msg = concat)
    # for r in restuarant:
    #     print(r.msg)

    # restaurant = Restaurant.objects.annotate(total_sales = Sum('sales__income')).values('name','total_sales')
    # print(restaurant)
    # print([r['total_sales'] for r in restaurant])

    # restaurant = Restaurant.objects.values('restuarant_type').annotate(
    #     num_ratings = Count('ratedrestaurant'),
    #     avg_rating = Avg('ratedrestaurant__rating')
    #     )
    # print(restaurant.values('name','num_ratings','avg_rating'))
    # print(restaurant)

    # restaurant = Restaurant.objects.annotate(total_sales = Sum('sales__income')).order_by('total_sales')
    # for r in restaurant:
    #     print(r.total_sales)
    # print(restaurant.aggregate(Avg_Sales = Avg('total_sales')))

    #F() Expression

    # rating = Rating.objects.filter(rating=3).first()
    # # rating.rating += 1
    # rating.rating = F('rating')+1 # what this do instead of taking the data out and put into the python memory and then insert into the db it doesn't pull out the data instead it do operations on the db level only. execute the above rating.rating +=1 it says the db to update the rating to 4 whereas F('rating')+1 says that please update the rating.rating = rating.rating + 1. So, data is not pulled from the db instead we keep the data on db and just said that do the operation instead pulling it out in python memory and then putting back the updated value into the db.
    # rating.save()

    # sales = Sales.objects.all()
    # for s in sales:
    #     s.expenditure = random.uniform(5,100);
    # Sales.objects.bulk_update(sales,['expenditure'])

    # sales = Sales.objects.filter(expenditure__gt=F('income')) #when we have to do the comparison btw 2 column of the same row we have to use F() expression.
    # sales = Sales.objects.annotate(
    #     profit = F('income') - F('expenditure')
    # )
    # print(sales.first().profit)

    # sales = Sales.objects.aggregate(
    #     profit = Count('id',filter=Q(income__gt=F('expenditure'))),
    #     loss = Count('id',filter=Q(income__lt=F('expenditure'))),
    # )
    # print(sales)

    # rating = Rating.objects.first()
    # print(rating.rating)
    # rating.rating = F('rating') + 1
    # rating.save()
    # rating.refresh_from_db()
    # print(rating.rating)

    #Q objects
    # it = Restaurant.FoodTypes.ITALIAN
    # mex = Restaurant.FoodTypes.MEXICAN
    # print(Restaurant.objects.filter(
    #     Q(restuarant_type=it) | Q(restuarant_type=mex)
    # ))


    # it = Restaurant.FoodTypes.ITALIAN
    # rest = Restaurant.objects.annotate(
    #     avg_rating = Avg('ratedrestaurant__rating'),
    #     n_rating = Count('ratedrestaurant__pk')
    #     )
    # rest = rest.annotate(
    #     rating_bucket = Case(
    #         When(avg_rating__gt=3.5,then=Value('Highly Rated')),
    #         When(avg_rating__range=(2.5,3.5),then=Value('Average Rated')),
    #         When(avg_rating__lt=2.5,then=Value('Low Rated')),
    #     )
    # )
    # print(rest.filter(rating_bucket='Highly Rated'))


    #Subquery,OuterRef
    # restaurant = Restaurant.objects.filter(restuarant_type__in=['IT','CH']) 
    # sales = Sales.objects.filter(restaurant__in=Subquery(restaurant.values('pk')))
    # print(len(sales))

    # sales = Sales.objects.filter(
    #     restaurant=OuterRef('pk')
    # ).order_by('-datetime')
    # restaurant = Restaurant.objects.annotate(
    #     latest_sales = Subquery(sales.values('income')[:1])
    # )
    # print(restaurant.values('id','latest_sales'))

    # restaurant = Restaurant.objects.filter(
    #     Exists(Rating.objects.filter(restaurant = OuterRef('pk'),rating=5))
    # )
    # print(restaurant.count())


    # Transaction(select_for_update)
    # with transaction.atomic():
    #     # book = Product.objects.get(name='Book') # now different transaction thread can access the Book row and can do the manipulation to it. This introduces the inconsistency to the db, now to solve that we lock the row on which one transaction works while other waits for the row to be unlocked.
    #     book = Product.objects.select_for_update().get(name='Book')
    #     time.sleep(60)



    # ContentTypes

    # content_type = ContentType.objects.get(app_label='core',model='restaurant')
    # # restaurant = content_type.model_class()
    # restaurant = content_type.get_object_for_this_type(name='Taco Bell')

    # print(restaurant)
    # print(restaurant.latitude)

    # GenericForeignKey

    comment = Comment.objects.first()
    # ctype = comment.content_type
    # print(ctype)
    # model = ctype.get_object_for_this_type(pk = comment.object_id)

    # model = comment.content_object # content_object will return the instance of the selected class with the help of the GenericForeignKey.So, we don't need to write the above three lines
    # print(model)
    # print(type(model))

    #Generic Relation ==> now we can fetch all the comments for a particular restaurant.

    # restro = Restaurant.objects.get(pk=3)
    # print(restro.comment.all())
    
    # comment = Comment.objects.filter(
    #     restaurant__restuarant_type = Restaurant.FoodTypes.CHINESE
    # )
    # print(comment)



    #Constraint 

    # restro = Restaurant.objects.first()
    # user = User.objects.first()

    # Rating.objects.create(
    #     restaurant=restro,
    #     user=user,
    #     rating=50023
    # )

    # Model Properties and Methods
    # restro = Restaurant.objects.first()
    # restro.nickname = "radjfas" # we don't need to save this to db becz the property function that we defined will be applied after the data is being pulled out from the db.So, the instance in restro we change the nickname of it and restro.nickname then got updated and the restro.restro_name is applied on updated instance of restro.
    # print(restro.nickname)
    # print(restro.name)
    # print(restro.restro_name)
    # print("DateOpened: ",restro.date_opened)
    # print("Same Year ?: ",restro.was_opened_same_year)
    # now = timezone.now().date()
    # restro.date_opened = now
    # referenced_date = now + timezone.timedelta(days=5)
    # print("After the Date",restro.is_opened_after(referenced_date))
    sale = Sales.objects.first();
    print(sale.suggested_tip)

