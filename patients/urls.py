from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter 
routers =  DefaultRouter()
routers.register(
    "api/patients",
    views.PatientViewSet,
    basename="patient"
)
urlpatterns = [
    path('', views.home, name='home'),
    path('register/',views.register_patient,name='register_patient'),
    path('success/',views.patient_success,name='patient_success'),
    path("", include(routers.urls)),
]

