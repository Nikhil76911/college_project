from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate
from django.shortcuts import redirect
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib import messages
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache, cache_control
from .models import *
from django.shortcuts import redirect, get_object_or_404
from .models import Authority

@csrf_exempt
@never_cache
def login(request):
    if request.method == "POST":
        uname = request.POST['username']
        password = request.POST['password']
        a = User.objects.filter(username=uname).first()
        if a:
            if uname == a.username:

                user = authenticate(request, username=uname, password=password)
                print("USER : ", user)

                if user is not None:
                    auth_login(request, user)
                    request.session['user_id'] = user.id  # Auth user ID

                    if user.groups.filter(name='admin').exists():
                        return redirect('home')


                    else:
                        messages.error(request, 'Invalid user')
                        return redirect('login')
                else:
                    messages.error(request, 'Username or password incorrect')
            else:
                messages.error(request, 'Invalid username')
                return redirect('login')

        else:
            messages.error(request, 'No such user exist in this platform')
            return redirect('login')
    return render(request, 'login.html')

def home(request):
    return render(request, 'home.html')

def view_users(request):
    a = User_Profile.objects.all()
    return render(request, 'view_users.html',{'a':a})

def manage_traffic_sign(request):
    return render(request, 'manage_traffic_sign.html')

def manage_authority(request):
    m = Authority.objects.all()
    return render(request, 'manage_authority.html',{'m':m})

def approve_authority(request, id):
    authority = get_object_or_404(Authority, id=id)
    authority.status = "approved"
    authority.save()
    return redirect('manage_authority')

def reject_authority(request, id):
    authority = get_object_or_404(Authority, id=id)
    authority.status = "rejected"
    authority.save()
    return redirect('manage_authority')

def view_spot_problem(request):
    p = Accident_Report.objects.all()
    return render(request, 'view_spot_problem.html')

def view_complaint(request):
    c = Complaints.objects.all()
    return render(request, 'view_complaint.html')



# ==================================================================================

@csrf_exempt
def login_user(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']

        user=authenticate(request,username=username,password=password)

        if user is not None:
            auth_login(request,user)
            request.session['user_id']=user.id

            if user.groups.filter(name='User'):
                return JsonResponse({'status':'ok','message':'Logged in successfully','lid':str(user.id),'group':'User'})
            elif user.groups.filter(name='Authority'):
                authority=Authority.objects.get(USER=user)
                if authority.status=='approved':
                    return JsonResponse({'status': 'ok', 'message': 'Logged in successfully', 'lid': str(user.id), 'group': 'Authority'})
                elif authority.status=='rejected':
                    return JsonResponse({'status':'no','message':'Your registration is rejected'})
                else:
                    return JsonResponse({'status':'no','message':'Your registration is waiting for approval'})
            else:
                return JsonResponse({'status':'no'})

        else:
            return JsonResponse({'status': 'no','message':'Invalid username or password'})

    return JsonResponse({'status': 'no'})


# ============================   User    ============================================================================



@csrf_exempt
def user_register(request):
    if request.method=='POST':
        name=request.POST['name']
        username=request.POST['username']
        email=request.POST['email']
        phone=request.POST['phone']
        password1=request.POST['password1']
        password2=request.POST['password2']

        if password1!=password2:
            return JsonResponse({'status':'error','msg':'Passwords not matching'})

        if User.objects.filter(username=username).exists():
            return JsonResponse({'status':'error','msg':'User already exists'})

        user=User.objects.create_user(username=username,password=password1,email=email)
        user.save()

        try:
            group=Group.objects.get(name='User')
        except Group.DoesNotExist:
            group=Group.objects.create(name='User')
        user.groups.add(group)

        User_Profile.objects.create(
            name=name,
            USER=user,
            phone=phone,
            email=email
        )
        return JsonResponse({'status':'ok','msg':'Registered successfully'})
    return JsonResponse({'status':'error'})


@csrf_exempt
def user_profile(request):
    lid = request.POST['lid']

    a = User_Profile.objects.get(USER=lid)

    data = {
        "name": a.name,
        "email": a.email,
        "phone": a.phone,
        "id": a.id,
        # add other fields you have in your model
    }

    return JsonResponse({'status': 'success', 'data': data})

@csrf_exempt
def user_forgot_password(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return JsonResponse({"status": "error", "msg": "Passwords do not match"})

        # STRICT PRINT DEBUGGING
        print("REQ USER:", username)
        print("REQ EMAIL:", email)

        try:
            user = User.objects.get(username=username)
            print("DB EMAIL:", user.email)
        except User.DoesNotExist:
            return JsonResponse({"status": "error", "msg": "Username does not exist"})

        # Check email separately
        if user.email.lower().strip() != email.lower().strip():
            return JsonResponse({"status": "error", "msg": "Email does not match"})

        # Update password
        user.set_password(password)
        user.save()

        return JsonResponse({"status": "ok", "msg": "Password reset successful"})

    return JsonResponse({"status": "error", "msg": "Invalid method"})





# ===========================Authority==============================================================================




@csrf_exempt
def authority_register(request):
    if request.method=='POST':
        name=request.POST['name']
        username=request.POST['username']
        email=request.POST['email']
        phone=request.POST['phone']
        place= request.POST['place']
        department= request.POST['department']
        password1=request.POST['password1']
        password2=request.POST['password2']

        if password1!=password2:
            return JsonResponse({'status':'error','msg':'Passwords not matching'})

        if User.objects.filter(username=username).exists():
            return JsonResponse({'status':'error','msg':'User already exists'})

        user=User.objects.create_user(username=username,password=password1)
        user.save()

        try:
            group=Group.objects.get(name='Authority')
        except Group.DoesNotExist:
            group=Group.objects.create(name='Authority')
        user.groups.add(group)

        Authority.objects.create(
            name=name,
            USER=user,
            phone=phone,
            place=place,
            department=department,
            email=email
        )
        return JsonResponse({'status':'ok','msg':'Registered successfully'})
    return JsonResponse({'status':'error'})
