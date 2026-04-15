from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import TODOO
from .models import TODOO, Profile
from .utils import send_sms
from datetime import date
from django.http import JsonResponse
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello World")

def home(request):
    return redirect('/todo/')

@login_required(login_url='/loginn/')
def home(request):
    return redirect('/todo/')
 
def todo_redirect(request):
    today = date.today().isoformat()
    return redirect('todo', date=today)
 
def signup(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        emailid = request.POST.get('emailid')
        pwd = request.POST.get('pwd')
        mobile = request.POST.get('mobile')
 
        # Check if username already exists
        if User.objects.filter(username=fnm).exists():
            messages.error(request, "Username already exists")
            return redirect('/signup/')
 
        user = User.objects.create_user(
            username=fnm,
            email=emailid,
            password=pwd
        )
        user.save()
 
        Profile.objects.create(user=user, mobile=mobile)
 
        try:
            print("SMS function called")
            send_sms(
                "+91" + mobile,
                f"Hi {fnm}, welcome to Todo App! Your account is created successfully."
            )
        except Exception as e:
            print("SMS failed:", e)
 
        messages.success(request, "Account created successfully. Please login.")
        return redirect('/loginn/')
 
    return render(request, 'signup.html')
 
 
def loginn(request):
    if request.method == 'POST':
        username = request.POST.get('fnm')
        password = request.POST.get('pwd')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('calendar_page')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'loginn.html')

 
def calendar_page(request):
    today = date.today().isoformat()
    return render(request, 'calendar.html', {'today': today})
 
@login_required(login_url='/loginn/')
def todo(request, date):
    if request.method == 'POST':
        title = request.POST.get('title')

        # Save task with selected date
        obj = TODOO.objects.create(
            title=title,
            user=request.user,
            date=date
        )

        # Send SMS notification
        try:
            profile = Profile.objects.get(user=request.user)
            mobile = profile.mobile
            send_sms(
                "+91" + mobile,
                f"✅ Task Created\nYour task '{title}' for {date} was added successfully."
            )
        except Exception as e:
            print("Task SMS failed:", e)

        return redirect('todo', date=date)

    # Show only tasks for the selected date
    res = TODOO.objects.filter(user=request.user, date=date).order_by('-date')
    return render(request, 'todo.html', {'res': res, 'selected_date': date})
 
 
@login_required(login_url='/loginn/')
def delete_todo(request, srno):
    obj = TODOO.objects.get(srno=srno)
    obj.delete()
    messages.success(request, "Task deleted.")
    return redirect('/todo/')

@login_required(login_url='/loginn/')
def complete_todo(request, srno):
    obj = TODOO.objects.get(srno=srno)
    obj.status = not obj.status  # Toggle completion status
    obj.save()

    # Send SMS notification
    try:
        profile = Profile.objects.get(user=request.user)
        mobile = profile.mobile

        status_message = "completed" if obj.status else "not completed"
        send_sms(
            "+91" + mobile,
            f"✅ Task '{obj.title}' is now {status_message}."
        )
    except Exception as e:
        print("Completion SMS failed:", e)

    messages.success(request, "Task status updated successfully.")
    return redirect('/todo/')


@login_required
def task_events(request):
    tasks = TODOO.objects.filter(user=request.user)

    events = []
    for task in tasks:
        events.append({
            "title": task.title,
            "start": task.date.isoformat(),
            "allDay": True,
        })

    return JsonResponse(events, safe=False)
 
 
@login_required(login_url='/loginn/')
def edit_todo(request, srno):
    obj = TODOO.objects.get(srno=srno)
 
    if request.method == 'POST':
        title = request.POST.get('title')
        obj.title = title
        obj.save()
        messages.success(request, "Task updated successfully.")
        return redirect('/todo/')
 
    return render(request, 'edit_todo.html', {'obj': obj})
 
 
def signout(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('/loginn/')