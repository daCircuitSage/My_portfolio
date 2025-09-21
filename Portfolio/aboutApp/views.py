from django.shortcuts import render

from django.shortcuts import render

def about(req):
    return render(req, 'about.html')
