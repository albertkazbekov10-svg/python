from django.urls import path
from .views import index,category,regis,log_out,log_in


urlpatterns = [
    path('',index,name='home'),
    path('category/<int:category_id>/',category,name='category'),
    path('registration/',regis,name='regis'),
    path('logout/',log_out,name='logout'),
    path('login/',log_in,name='login')

]