from django.shortcuts import render
import re
from django.http import HttpResponse

def email(request, email):
    padrao = r'^[\w\.-]+@[\w\.-]+\.\w{2,4}$'
    if re.match(padrao, email):
        return HttpResponse(f"E-mail válido: {email}")
    return HttpResponse("E-mail inválido!")



# Create your views here.
