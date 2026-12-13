from django.db import connection
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as user_login, logout as user_logout
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import Messages


def login(request, username, password):
    cursor = connection.cursor()
    user = cursor.execute('SELECT id FROM auth_user WHERE username="'+ username +'" AND password="'+ password +'"').fetchone()
    if user:
        request.session['user_id'] = user[0]
        return True
    return False

    """ FIX:
    user = authenticate(username=username, password=password)
    if user:
        user_login(request, user)
        return True

    return False
    """

def logout(request):
    if 'user_id' in request.session:
        del request.session['user_id']
    return redirect('/messageboard/')
    
    """FIX:
    user_logout(request)
    return redirect('/messageboard/')
    """

def send_message(request, user_id):
    message = request.POST.get('message')
    Messages.objects.create(user_id=user_id, message=message)
    # FIX: Messages.objects.create(user=request.user, message=message)

def delete(request, msg_id):
    msg = Messages.objects.get(pk=msg_id)
    msg.delete()
    return redirect('/messageboard/')

    """FIX
    message = Messages.objects.get(pk=msg_id)
    if message.user == request.user:
        message.delete()
    return redirect('/messageboard/')
    """

def index(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
    else:
        user_id = None

    if request.method == 'POST':
        send_message(request, user_id)

    messages = Messages.objects.all()

    return render(request, 'messageboard/index.html', {'messages': messages, 'user': user_id})

    """FIX:
    if request.user:
        user_id = request.user.id

    if request.method == 'POST':
            send_message(request, user_id)
            return redirect('/messageboard/')

    messages = Messages.objects.all()
    
    return render(request, 'messageboard/index.html', {'messages': messages, 'user': user_id})
    """

def login_page(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if login(request, username, password):
            return redirect('/messageboard/')
        else:
            error = 'Invalid username or password'
    
    return render(request, 'messageboard/login.html', {'error': error})

def register(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(username=username).exists():
            """FIX:
            try:
                validate_password(password=password)
                User.objects.create_user(username=username, password=password)
            
            except ValidationError as error:
                return render(request, 'messageboard/register.html', {'errors': error.messages})
            """
            User.objects.create(username=username, password=password)

            if login(request, username, password):
                return redirect('/messageboard/')

    return render(request, 'messageboard/register.html')
