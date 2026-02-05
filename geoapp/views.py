from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .serializers import *
from .models import *
from rest_framework import status

class TestView(APIView):
  serializer_class = HospitalsSerializer

  def get(self, request):
    queryset = Hospitals.objects.all()
    serializer = self.serializer_class(queryset, many=True)
    return Response(serializer.data)# Create your views here.

  def post(self, request):
        serializer = HospitalsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
  def put(self, request, hospital_id=None):
        try:
            hospital = Hospitals.objects.get(pk=hospital_id)
        except Hospitals.DoesNotExist:
            return Response({"error": "Hospital not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = self.serializer_class(hospital, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)