from django.urls import path
from . import views

urlpatterns = [
path('',views.home,name='home'),
path('category/<str:category_name>/',views.category_view,name='category_view'),
path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
path('cart/', views.view_cart, name='view_cart'),
path('clear-cart/', views.clear_cart),
path('remove-from-cart/<int:product_id>/', views.remove_from_cart),
path('update-cart/<int:id>/<str:action>/', views.update_cart, name='update_cart'),
path('login/', views.custom_login, name='login'),
path('logout/', views.custom_logout, name='logout'),
path('signup/', views.signup, name='signup'),
path('place-order/', views.place_order, name='place_order'),
path('my-orders/', views.order_history, name='order_history'),

]