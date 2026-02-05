from django.urls import path
from .views import *

urlpatterns = [
  path('test/', TestView.as_view(), name='test'),
  path('test/<int:hospital_id>/', TestView.as_view(), name='test-detail'),
]