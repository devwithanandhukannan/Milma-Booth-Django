from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from mainapp.customer_views import Uhome_page, feedbck

urlpatterns = [
   path('',Uhome_page.as_view()),
   path('feedbacks',feedbck.as_view()),
   


]
def urls():
    return urlpatterns,'customer','customer'