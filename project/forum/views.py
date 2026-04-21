

# Create your views here.
import json

from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from .forms import CustomUserCreationForm
from rest_framework import viewsets
from .models import Celebrity
from .serializer import CelebritySerializer


@ensure_csrf_cookie
def test_user_creation(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body or '{}')
        except json.JSONDecodeError:
            return JsonResponse({'success': False, 'error': 'Invalid JSON body.'}, status=400)

        form = CustomUserCreationForm(data)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True})
        return JsonResponse({'success': False, 'errors': form.errors}, status=400)
    if request.method != 'GET':
        return JsonResponse({'success': False, 'error': 'Method not allowed.'}, status=405)
    return render(request, 'test_user_creation.html')


@ensure_csrf_cookie
def login_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body or '{}')
        except json.JSONDecodeError:
            return JsonResponse({'success': False, 'error': 'Invalid JSON body.'}, status=400)

        user = authenticate(
            request,
            username=data.get('username'), 
            password=data.get('password'),
        )
        if user is not None:
            login(request, user)
            return JsonResponse({'success': True, 'username': user.username})
        return JsonResponse({'success': False, 'error': 'Invalid username or password.'}, status=401)
    if request.method != 'GET':
        return JsonResponse({'success': False, 'error': 'Method not allowed.'}, status=405)
    return render(request, 'login.html')


def me(request):
    if request.user.is_authenticated:
        return JsonResponse({'username': request.user.username})
    return JsonResponse({'username': None})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Method not allowed.'}, status=405)


class CelebrityViewSet(viewsets.ModelViewSet):
    queryset = Celebrity.objects.all()
    serializer_class = CelebritySerializer




