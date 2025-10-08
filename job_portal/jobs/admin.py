from django.contrib import admin
from .models import Jobs,Application

class JobsAdmin(admin.ModelAdmin):
    list_display =['id','title','location','salary_range','closing_date']
    #list_editable =['title','location','salary_range','closing_date']
    search_fields = ['title']

admin.site.register(Jobs,JobsAdmin)


class ApplicationAdmin(admin.ModelAdmin):
    list_display =['id','user_name','job','name','email','resume']
admin.site.register(Application,ApplicationAdmin)