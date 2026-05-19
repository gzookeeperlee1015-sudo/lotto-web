from django.urls import path
from . import views

app_name = 'lotto'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('buy/', views.TicketCreateView.as_view(), name='buy'),
    path('my-tickets/', views.TicketListView.as_view(), name='my_tickets'),
]