from django.db import models
from django.core.validators import ValidationError, FileExtensionValidator, MinValueValidator
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=150, unique=True, verbose_name="Nomi")

    def __str__(self):
        return f"{self.name}"

    def __repr__(self):
        return f"PK: {self.pk}. {self.name}"
    class Meta:
        verbose_name = 'Bo\'lim  '
        verbose_name_plural = 'Bo\'limlar  '

class Company(models.Model):
    COUNTRY = [
        ('uz', 'Uzbekistan'),
        ('kr', 'Janubiy Korea'),
        ('us', 'AQSh'),
        ('de', 'Germaniya'),
        ('cn', 'Xitoy'),
        ('jp', 'Yaponiya')
    ]
    name = models.CharField(max_length=255 ,verbose_name='Kompaniya nomi')
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name='Manzili')
    country = models.CharField(max_length=2, choices=COUNTRY, default='uz', verbose_name='Mamlakati')
    description = models.TextField(blank=True, null=True, verbose_name='Haqida')
    created_at = models.DateField(auto_now_add=True, verbose_name="Tashkil topgan sanasi")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Kompaniya  '
        verbose_name_plural = 'Kompaniyalar  '
        ordering = ('address',)


class Feature(models.Model):
    pozitiya = models.CharField(max_length=100, unique=True)
    icon = models.CharField(max_length=50, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.pozitiya

    class Meta:
        verbose_name = 'Xususiyat  '
        verbose_name_plural = 'Xususiyatlar  '

class Car(models.Model):
    name = models.CharField(max_length=100, verbose_name='Nomi')
    model = models.CharField(max_length=100, verbose_name='Modeli')
    video = models.FileField('videos/', null=True, blank=True,
                             validators=[FileExtensionValidator(['mp4', 'avi','mov'])])
    text = models.TextField(blank=True, null=True, verbose_name='Haqida')
    price = models.DecimalField(max_digits=10, decimal_places=2,
                                validators=[MinValueValidator(0)])
    views = models.IntegerField(default=0, verbose_name='Ko\'rishlar soni')
    image = models.ImageField(upload_to="images/", blank=True, null=True,verbose_name='Rasm')
    category = models.ForeignKey(Category, on_delete=models.CASCADE,verbose_name='bo\'limi')
    company = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True, verbose_name='kompaniyasi')
    features = models.ManyToManyField(Feature, related_name='cars', blank=True, verbose_name='pozitsiyasi')
    created = models.DateTimeField(auto_now_add=True, verbose_name='Qo\'shilgan vaqti')
    updated = models.DateTimeField(auto_now=True, verbose_name='Yangilangan vaqti ')
    published = models.BooleanField(default=True, verbose_name='ha/yoq')

    def __str__(self):
        return f"{self.name}"

    def __repr__(self):
        return f"PK: {self.pk}. {self.name}"

    class Meta:
        verbose_name = 'Avtomobil  '
        verbose_name_plural = 'Avtomobillar  '
        ordering = ('-created',)


class Comment(models.Model):
    text = models.TextField(max_length=500, verbose_name='Fikr bildirish')
    created = models.DateTimeField(auto_now_add=True, verbose_name='Vaqti :')
    car = models.ForeignKey(Car, on_delete=models.CASCADE, verbose_name='Ushbu avtomobilga')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='Foydalanuvchi')
    edited = models.BooleanField(default=False, verbose_name='Tahrirlash')

    def __str__(self):
        return self.user.username

    def __repr__(self):
        return f"PK: {self.pk}. {self.text}"

    def save(self, *args, **kwargs):

        if self.pk:
            old = Comment.objects.get(pk=self.pk)
            if old.text != self.text:
                self.edited = True
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Izoh  '
        verbose_name_plural = 'Izohlar  '


    # def clean(self):
    #     if self.price <= 0:
    #         raise ValidationError("Avtomobil narxi '0' dan katta bo'lishi shart!!!")
    #     if not self.name.islower():
    #         raise ValidationError("Avtomobil nomi kichik haflardan iborat bo'lishi kerak!!!")


class BookMark(models.Model):
    car  = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='bookmarks', verbose_name='Avtomobil')
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Foydalanuvchi')

    def __str__(self):
        return f"{self.user.username} -> {self.car.name}"

    class Meta:
        verbose_name = 'Tanlangan  '
        verbose_name_plural = 'Tanlanganlar  '