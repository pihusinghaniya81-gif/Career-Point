from django.shortcuts import render, redirect

from .models import signup
from .models import PostAJob
from .models import ApplyJob
from .models import UserProfile

from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib.auth.models import User 
# Create your views here.

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'About.html')

def postajob(request):

     if request.method  ==  "POST":
        jobdetail = request.POST.get("jobdetail")
        location = request.POST.get("location")
        minsalari = request.POST.get("minsalari")
        maxsalari = request.POST.get("maxsalari")
        description = request.POST.get("description")
        company = request.POST.get("company")
        companywebsite = request.POST.get("companywebsite")

        PostAJob.objects.create(
            jobdetail =   jobdetail,
            location =  location ,
            minsalari =  minsalari ,
            maxsalari =  maxsalari ,
            description = description ,
            company = company,
            companywebsite = companywebsite 

        )
        return redirect("/postajob")
    
     return render(request, 'PostaJob.html')

#show data
def Postajobdata(request):
      
      data=PostAJob.objects.all()
      return render(request,"Postajobdata.html",{
          "student":data
      })

def companies(request):
    return render(request, 'Companies.html')

def Salariguide(request):
    return render(request, 'Salariguide.html')

def resume(request):
    return render(request, 'resum.html')
   
def interviews(request):
    return render(request, 'interview.html')

def delhi(request):
    return render(request, 'delhi.html')

def hyderabad (request):
    return render(request, 'hyderabad.html')

def pune (request):
    return render(request, 'pune.html')

def lucknow (request):
    return render(request, 'lucknow.html')

def noida(request):
    return render(request, 'noida.html')

def Signup(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        Confirmpassword = request.POST.get("Confirmpassword")

        # Password check
        if password != Confirmpassword:
            return render(request, 'signup.html', {
                'error': 'Password and Confirm Password do not match'
            })

        # Check if user already exists
        if User.objects.filter(username=name).exists():
            return render(request, 'signup.html', {
                'error': 'This name is already registered'
            })

        # Create Django User
        User.objects.create_user(
            username=name,
            email=email,
            password=password
        )

        # Your existing signup model
        signup.objects.create(
            name=name,
            email=email,
            password=password,
            Confirmpassword=Confirmpassword
        )

        return redirect("/login")

    return render(request, 'signup.html')

#show data

def Signupdata(request):
      
    data=signup.objects.all()
    return render(request,"signupdata.html",{
          "student":data
      })


def applyJob(request):
      if request.method  ==  "POST":
            name = request.POST.get("name")
            email = request.POST.get("email")
            mobilenumber = request.POST.get("mobilenumber")
            location = request.POST.get("location")
            jobrole = request.POST.get("jobrole")
            position = request.POST.get("position")
            technology = request.POST.get("technology")
            experience = request.POST.get("experience")
            exceptsalari=request.POST.get('exceptsalari')
    
            ApplyJob.objects.create(
                name=name,
                email=email,
                mobilenumber=mobilenumber,
                location=location,
                jobrole=jobrole,
                position=position,
                technology=technology,
                experience=experience,
                exceptsalari=exceptsalari
    
            )
            return redirect("/applyjob")
      return render(request, 'Applyjob.html')

#show data:
def Applyjobdata(request):
      
    data=ApplyJob.objects.all()
    return render(request,"Applyjobdata.html",{
          "student":data
      })


def login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            auth_login(request, user)
            return redirect('/dashboard/')

        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')

@login_required(login_url='/login')
def dashboard(request):
    return render(request, 'dashboard/dashboard.html')


@login_required(login_url='/login')
def application(request):
    return render(request,'dashboard/application.html')


@login_required(login_url='/login')
def profile(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        # User information
        request.user.first_name = request.POST.get('full_name', '').strip()
        request.user.email = request.POST.get('email', '').strip()
        request.user.save()

        # Profile information
        profile.phone = request.POST.get('phone', '')
        profile.location = request.POST.get('location', '')
        profile.job_type = request.POST.get('job_type', '')
        profile.about_me = request.POST.get('about_me', '')
        profile.education = request.POST.get('education', '')
        profile.skills = request.POST.get('skills', '')

        # Resume upload
        if request.FILES.get('resume'):
            profile.resume = request.FILES.get('resume')

        profile.save()

        return redirect('/profile/')

    return render(request, 'dashboard/profile.html', {
        'profile': profile,
        'user': request.user
    })



@login_required(login_url='/login')
def saved(request):
    return render(request, 'dashboard/saved.html')


def user_logout(request):
    logout(request)
    return redirect('/')


def search_jobs(request):
    job_title = request.GET.get('job_title', '').strip()
    location = request.GET.get('location', '').strip()

    jobs = PostAJob.objects.all()

    if job_title:
        jobs = jobs.filter(jobdetail__icontains=job_title)

    if location:
        jobs = jobs.filter(location__icontains=location)

    return render(request, 'home/search_results.html', {
        'jobs': jobs,
        'job_title': job_title,
        'location': location,
    })