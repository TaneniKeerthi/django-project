from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def biriyani(request):
    return HttpResponse('i love biriyani')
def chikenfry(request):
    return HttpResponse('good combination with biriyani')