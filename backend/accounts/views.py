from django.http import HttpResponse

def home(request):
    return HttpResponse("MediAssist AI - Your Healthcare Information Assistant")

def about(request):
    return HttpResponse("MediAssist AI provides accessible healthcare information.")

# Create your views here.
