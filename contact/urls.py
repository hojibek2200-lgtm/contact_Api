
from .views import ContactListApiView, ContactCreateAPIView, ContactUpdateAPIView, \
    ContactDeleteAPIView, ContactRetrieveAPIView, ContactMixedAPIView
from django.urls import path


urlpatterns = [
   path ('contact/', ContactListApiView.as_view(), name='contact_list'),
    path('contact/create/',ContactCreateAPIView.as_view(),name='create_contact'),
    path('contact/update/<int:pk>/',ContactUpdateAPIView.as_view(),name='update_contact'),
    path('contact/delete/<int:pk>/',ContactDeleteAPIView.as_view(),name="delete_contact"),
    path('contact/detail/<int:pk>/', ContactRetrieveAPIView.as_view(),name='contact_detail'),
    path('contact/mixed/<int:pk>/',ContactMixedAPIView.as_view(),name='Mixed_contact')
]