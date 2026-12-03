from django.http import HttpResponse
from AccountApp.models import Specialty
from django.shortcuts import render
from django.views.generic import CreateView, ListView
from django.urls import reverse_lazy

# Create your views here.

def home(request, username):
    return HttpResponse(f"Hello {username}")

#def listSpecialities(request):
    list = Specialty.objects.all()
    return render(request, 'account/list.html', {'specialities': list})
def detailSpeciality(request, id):
    try:
        speciality = Specialty.objects.get(id=id)
        list_doc = speciality.doctors.all()
    except Specialty.DoesNotExist:
        return HttpResponse("Specialty not found", status=404)
    return render(request, 'account/detail.html', {'spec': speciality, 'doctors': list_doc})
class listSpecialities(ListView):
    model = Specialty
    template_name = 'account/list.html'
    context_object_name = 'specialities'
class AddSpecialityView(CreateView):
    model = Specialty
    fields = '__all__'
    template_name = 'account/form.html'
    success_url = reverse_lazy('listSpecialities')
    