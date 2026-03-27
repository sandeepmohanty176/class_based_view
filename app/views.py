from django.shortcuts import render
from django.http import HttpResponse
from app.forms import *
from django.views.generic import View

# Create your views here.

def fbv(request):
    ESMFO=SchoolMf()
    d={'ESMFO':ESMFO}
    if request.method=='POST':
        SMFDO=SchoolMf(request.POST)
        if SMFDO.is_valid():
            return HttpResponse('data is created.......')
    return render(request,'fbv.html',d)

class cbv(View):
    def get(self,request):
        ESMFO=SchoolMf()
        d={'ESMFO':ESMFO}
        return render(request,'cbv.html',d)
    def post(self,request):
        if request.method=='POST':
            SMFDO=SchoolMf(request.POST)
            if SMFDO.is_valid():
                return HttpResponse('data created successfully')
            else:
                return HttpResponse('invalid data')
            