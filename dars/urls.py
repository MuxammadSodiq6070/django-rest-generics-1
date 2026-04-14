from django.urls import path
from .import views


urlpatterns = [
    path('test/', views.TestApiView.as_view()),
    path('test/<int:pk>/', views.TestDetailApiView.as_view()),

]