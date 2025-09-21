from django.shortcuts import render

from django.shortcuts import render

def project(req):
    return render(req, 'projects.html')
