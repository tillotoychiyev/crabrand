from django.contrib import admin



from .models import Car, Category, Comment, BookMark, Company, Feature

admin.site.site_header = "INAMARKA AVTOMOBIL"
admin.site.site_title = "INAMARKA AVTOMOBIL"
admin.site.login_template = 'admin/login.html'
admin.site.logout_template = 'admin/logout.html'



admin.site.register(Car)
admin.site.register(Category)
admin.site.register(Comment)
admin.site.register(BookMark)
admin.site.register(Company)
admin.site.register(Feature)
