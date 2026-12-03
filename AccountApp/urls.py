from django.urls import path
from AccountApp.views import AddSpecialityView, detailSpeciality, home, listSpecialities

urlpatterns = [
    path('home/<str:username>/', home, name='homePage'),
    #path('specialities/', listSpecialities, name='listSpecialities'),
    path('specialities/<int:id>/', detailSpeciality, name='detailSpeciality'),
    path('specialities/', listSpecialities.as_view(), name='listSpecialities'),
    path('specialities/add/', AddSpecialityView.as_view(), name='addSpeciality'),
]