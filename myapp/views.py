from django.shortcuts import render,redirect
from myapp.models import Browseskills,User
from django.contrib import messages
from django.contrib.auth import authenticate,login
from django.contrib.auth.decorators import login_required

# Create your views here.
def home_page(request):

    return render(request,"myapp/index.html")


def browse_page(request):
    skill_list=Browseskills.objects.all()
    unique_places = sorted(set(i.skills_location for i in skill_list), key=lambda x: x.lower())
    mydict={"skills_list":skill_list,"place":unique_places}
    return render(request,"myapp/browse.html",mydict)

def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not User.objects.filter(username=username).exists():
            messages.error(request, "Invalid username !!")
            return redirect("/log-in-page")
    
        user = authenticate(username=username , password = password)

        if user is None:
            messages.error(request,"Invalid Password")
            return redirect("log-in-page")
        else:
            login(request , user)
            return render(request,"myapp/browse.html")

    return render(request,"myapp/login.html")


def signup_page(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Check for duplicate username or email
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return render(request, "myapp/signup.html")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return render(request, "myapp/signup.html")

        name_parts = fullname.strip().split(' ', 1)
        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else ''

        user = User.objects.create(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
        )
        user.set_password(password)
        user.save()

        messages.success(request, "Account created successfully!")
        return redirect('/log-in-page/') 

    return render(request, "myapp/signup.html")

@login_required
def post_skill(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("Description")
        location= request.POST.get("Location")
        mode = request.POST.get("Mode")
        timing = request.POST.get("Timing")
        requirements= request.POST.get("Requirements")

        skill = Browseskills(skills_title=title,skills_description=description,skills_location=location,skills_mode=mode,skills_timing=timing,skills_requirements=requirements)
        skill.save()

        return redirect('/')
    return render(request,"myapp/post_skills.html")