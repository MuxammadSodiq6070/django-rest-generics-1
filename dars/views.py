from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Test
from .seralizers import TestSerializer


class TestApiView(ListCreateAPIView):
    queryset = Test.objects.all()
    serializer_class = TestSerializer


class TestDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Test.objects.all()
    serializer_class = TestSerializer