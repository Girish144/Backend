from django.shortcuts import render
from .models import college

# Create your views here.
def college_view(request):
    data=college.objects.all()
    return render(request,'coll.html',{'data':data})
