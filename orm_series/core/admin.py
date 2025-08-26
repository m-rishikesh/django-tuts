from django.contrib import admin
from core.models import Restaurant,Sales,Rating,Product,Order,Comment,Task
from django.contrib.contenttypes.admin import GenericTabularInline
# Register your models here.

#pwd = raj993481
#username = admins

class CommentAdmin(GenericTabularInline):
    model = Comment
    max_num = 1

class RestaurantAdmin(admin.ModelAdmin):
    list_display = ['id','name','date_opened']
    inlines = [CommentAdmin]

class RatingAdmin(admin.ModelAdmin):
    list_display = ['id','rating']

class CommentAdmin(admin.ModelAdmin):
    list_display = ['text','object_id','content_type','content_object']

admin.site.register(Restaurant,RestaurantAdmin)
admin.site.register(Sales)
admin.site.register(Rating,RatingAdmin)
admin.site.register(Product)
admin.site.register(Order)
admin.site.register(Comment,CommentAdmin)
admin.site.register(Task)