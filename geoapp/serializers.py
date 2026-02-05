from rest_framework import serializers
from .models import *

class HospitalsSerializer(serializers.ModelSerializer):
  class Meta:
    model = Hospitals
    fields = [  
      'hospital_id',
      'hospital_name',
      'hospital_type',]