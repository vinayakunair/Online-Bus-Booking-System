from django.conf import settings
from django.urls import path
from .views import*

from  django.conf import settings
from django.conf.urls.static import static

urlpatterns=[
    path('registerpage',registerpage,name='register'),
    path('loginpage',loginpage,name='login'),
    path('logoutpage',logoutpage,name='logout'),
    path('Profilepage',profilepage,name='profile'),
    path('basepage',basepage),
    path('mainpage',mainpage,name='mainpagefyb'),
    path('bussearchpage',buspage, name='buspage' ),
    path('payment/<int:bus_id>/',payment_page, name='paymentpage'),
    path('booking', booking_confirmed, name='booking_confirmed'),
    path('count',mycount)

]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



