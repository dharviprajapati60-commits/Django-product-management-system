from django.urls import path
from .views import product_list_view, add_product_view,  product_detail_view,update_product_view,delete_product_view

urlpatterns = [

    path('',product_list_view,name='product_list'),
    path('add/',add_product_view,name='add_product'),
    path('<int:id>/',product_detail_view,name='product_detail'),
    path('edit/<int:id>/',update_product_view,name='update_product'),
    path('delete/<int:id>/',delete_product_view,name='delete_product')
]