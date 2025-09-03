from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def milk(request):
    return HttpResponse('milk is good for calcium deficency')
def kitkat(request):
    return HttpResponse('i love kitkat')