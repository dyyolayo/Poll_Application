from django.contrib import admin

from .models import Question
# Register your models here.

#now we can see the Question model in our admin page
admin.site.register(Question)

