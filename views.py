from datetime import datetime
from http.client import responses

from django.shortcuts import render
from django.http import HttpResponse
from django.template import context
from django.template.context_processors import request

from free.models import Message

# Create your views here.
def index(request):
    if request.method == 'POST':
        content = request.POST.get('content')
        user = request.user

        Message.objects.create(content=content, user=user)
    context = {}

    context['messages'] = Message.objects.order_by('-created_at')

    return render(request, 'index.html', context=context)  # Fixed argument syntax

def details(request, id):
    if request.method =='POST':
        content = request.POST.get('content')
        user = request.user

        Message.objects.create(content=content, user=user, response_to_id=id)

    context = {}
    context['message'] = Message.objects.get(id=id)  # Cette ligne doit être parfaitement alignée avec la précédente
    context['comments'] = Message.objects.filter(response_to=id)

    print(context)

    return render(request, 'details.html', context=context)
