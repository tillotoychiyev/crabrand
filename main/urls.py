from django.urls import path

from .views import (home, about, car_detail, car_by_category, add_car,
                    update_car, delete_car, created_comment, update_comment, delete_comment, add_bookmark)

urlpatterns = [
    path('', home, name='home'),
    path('category/<int:category_id>/', car_by_category, name='car_by_category'),
    path('about/', about, name='about'),
    path('car/<int:car_id>/', car_detail, name='detail'),
    path('car/<int:pk>/update/', update_car, name='update_car'),
    path('car/<int:pk>/delete/', delete_car, name='delete_car'),
    path('car/add/comment<int:car_id>/', created_comment, name='created_comment'),
    path('car/update/comment/<int:comment_id>/', update_comment, name='updated_comment'),
    path('car/delete/comment/<int:comment_id>/<int:car_id>/', delete_comment, name='deleted_comment'),
    path('car/add/', add_car, name="add_car"),
    path('cars/add/bookmark/<int:car_id>/', add_bookmark, name='add_bookmark')
]