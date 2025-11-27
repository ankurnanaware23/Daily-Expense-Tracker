from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import *
import json


# Create your views here.




#Signup API
@csrf_exempt
def signup(request):
    if request.method == 'POST':
        # Logic for user signup

        data = json.loads(request.body)
        fullname = data.get('FullName')
        email = data.get('Email')
        password = data.get('Password')

        # if any field is missing
        if not fullname or not email or not password:
            return JsonResponse({'error': 'All fields are required'}, status=400)
        
        # if email already exists
        if UserDetail.objects.filter(Email=email).exists():
            return JsonResponse({'error': 'Email already exists'}, status=400)
        
        # if password is less than 6 characters
        if password.length < 6:
            return JsonResponse({'error': 'Password must be at least 6 characters long'}, status=400)
        
        #  if above given conditions are failed then create user
        UserDetail.objects.create(Fullname = fullname, Email = email, Password = password)

        return JsonResponse({'message': 'User signed up successfully'}, status=201)
    
    return JsonResponse({'error': 'Invalid request method'}, status=400)
