from django.contrib import admin
from django.utils.safestring import mark_safe
from django.db import models
from django import forms

from .models import Car, Category, Comment, BookMark, Company, Feature

admin.site.site_header = "INAMARKA AVTOMOBIL"
admin.site.site_title = "INAMARKA AVTOMOBIL"
# admin.site.login_template = 'admin/login.html'
# admin.site.logout_template = 'admin/logout.html'


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    exclude = ('user', )
    readonly_fields = ('edited',)
    formfield_overrides = {
        models.TextField:{
            'widget': forms.Textarea(attrs={
                'rows': 3,
                'cols': 80,
            })
        },
    }

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'views', 'model','category', 'published', 'company', 'get_image', 'get_video', 'chegirma')
    list_display_links = ('name', )
    list_filter = ('category', 'published','company')
    list_editable = ('category', 'published', 'price', 'company')
    search_fields = ('name', 'text', 'category__name', 'company__name')
    inlines = [
        CommentInline
    ]

    def save_formset(self, request, form, formset, change):
        instances = formset.save(commit=False)

        for obj in instances:
            if not obj.user:
                obj.user = request.user
            obj.save()

        formset.save_m2m()

    @admin.display(description='Rasmi')
    def get_image(self, car):
        if car.image:
            return mark_safe(f'<img src="{car.image.url}" width=100" style="border-radius: 20px;">')
        else:
            return '-'

    # get_image.short_description='Rasmi'

    @admin.display(description='Videosi')
    def get_video(self, car):
        if car.video:
            return mark_safe(f'<video src="{car.video.url}" "width=100" controls></video>')
        else:
            return '-'

    # get_video.short_description='Videosi'

    @admin.display(description='10% chegirma!!')
    def chegirma(self, car):
        return car.price - (car.price * 10) / 100



    readonly_fields = ('views', )

    fieldsets = [
        (
            None,
            {
                'fields':['name', 'text']
            }
        ),
        (
            'Narxlar',
            {
                'fields' :['price', 'views'],
                # 'classes':['collapse']
            }
        ),
        (
            'Medialar',
            {
                'fields' :['image', 'video'],
                # 'classes': ['collapse']
            }
        ),
        (
            'Qolganlar',
            {
                'fields': ['company', 'category', 'published' ],
                # 'classes': ['collapse']
            }
        )
    ]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass

@admin.register(BookMark)
class BookMarkAdmin(admin.ModelAdmin):
    pass

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    pass


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    pass