from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Profile, SkillCategory, Project, Experience, Education
from .forms import ContactForm


def get_profile():
    return Profile.objects.first()


def home(request):
    context = {
        "profile": get_profile(),
        "featured_projects": Project.objects.filter(is_featured=True)[:3],
        "skill_categories": SkillCategory.objects.prefetch_related("skills")[:4],
    }
    return render(request, "core/home.html", context)


def about(request):
    context = {
        "profile": get_profile(),
        "experiences": Experience.objects.all(),
        "educations": Education.objects.all(),
        "skill_categories": SkillCategory.objects.prefetch_related("skills"),
    }
    return render(request, "core/about.html", context)


def projects(request):
    context = {
        "profile": get_profile(),
        "projects": Project.objects.all(),
    }
    return render(request, "core/projects.html", context)


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    context = {
        "profile": get_profile(),
        "project": project,
        "other_projects": Project.objects.exclude(slug=slug)[:3],
    }
    return render(request, "core/project_detail.html", context)


def resume(request):
    context = {
        "profile": get_profile(),
        "experiences": Experience.objects.all(),
        "educations": Education.objects.all(),
        "skill_categories": SkillCategory.objects.prefetch_related("skills"),
    }
    return render(request, "core/resume.html", context)


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks for reaching out! Your message has been sent successfully.")
            return redirect("core:contact")
    else:
        form = ContactForm()
    context = {"profile": get_profile(), "form": form}
    return render(request, "core/contact.html", context)
