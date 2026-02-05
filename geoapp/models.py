from django.db import models

# Create your models here.
class Hospitals(models.Model):
  hospital_id = models.IntegerField(primary_key=True)
  hospital_name = models.CharField(max_length=100)
  hospital_type = models.CharField(max_length=100)

  class Meta:
    db_table = 'tbl_hospitals'