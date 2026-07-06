from django.shortcuts import render
from .models import Contact, Project, Skill

# Create your views here.
from django.shortcuts import render, redirect
from .forms import ContactForm


def home(request):

    skills = Skill.objects.all()

    return render(
        request,
        'scoop_app/home.html',
        {
            'skills': skills
        }
    )


def projects(request):

    projects = Project.objects.all()

    return render(
        request,
        'scoop_app/projects.html',
        {
            'projects': projects
        }
    )


from django.shortcuts import render
from .forms import ContactForm


def contact(request):

    success = False
    error = False

    if request.method == "POST":

        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            success = True

            form = ContactForm()

    else:
        error = True
        form = ContactForm()

    return render(request, 'scoop_app/contact.html', {
        'form': form,
        'success': success,
        'error': error
    })
    
    

    
    