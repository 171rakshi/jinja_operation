from django.shortcuts import render

# Create your views here.
def jinjaop(request):
    d={'a':50,'b':9}
    return render(request,'jinjaop.html',d)