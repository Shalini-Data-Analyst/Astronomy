from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.views.decorators.http import require_POST
from .models import CelestialObject, Profile
from .forms import SignUpForm, ObjectForm, ProfileForm, InquiryForm
PLANETS = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
def home(request):
    featured = CelestialObject.objects.filter(featured=True)[:6]
    return render(request, "core/home.html", {"featured": featured, "planets": PLANETS})
def catalog(request):
    qs = CelestialObject.objects.all().order_by("name")
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    if q: qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q))
    if category: qs = qs.filter(category=category)
    page = Paginator(qs, 9).get_page(request.GET.get("page"))
    return render(request, "core/catalog.html", {"page": page, "q": q, "category": category})
def object_detail(request, pk):
    item = get_object_or_404(CelestialObject, pk=pk)
    return render(request, "core/object_detail.html", {"item": item})
@login_required
def object_create(request):
    form = ObjectForm(request.POST or None)
    if form.is_valid():
        form.save(); messages.success(request, "Object added to the catalog."); return redirect("catalog")
    return render(request, "core/object_form.html", {"form": form, "heading": "Add object"})
@login_required
def object_edit(request, pk):
    item = get_object_or_404(CelestialObject, pk=pk)
    form = ObjectForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save(); messages.success(request, "Object updated."); return redirect("object_detail", pk=item.pk)
    return render(request, "core/object_form.html", {"form": form, "heading": "Edit object"})
@login_required
def object_delete(request, pk):
    item = get_object_or_404(CelestialObject, pk=pk)
    if request.method == "POST":
        item.delete(); messages.success(request, "Object removed."); return redirect("catalog")
    return render(request, "core/object_confirm_delete.html", {"item": item})
def signup(request):
    form = SignUpForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        Profile.objects.get_or_create(user=user)
        login(request, user); messages.success(request, "Welcome aboard! Account created.")
        return redirect("catalog")
    return render(request, "core/signup.html", {"form": form})
@login_required
def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile_obj)
    if form.is_valid(): form.save(); messages.success(request, "Profile saved."); return redirect("profile")
    return render(request, "core/profile.html", {"form": form, "profile_obj": profile_obj})
def inquiry(request):
    form = InquiryForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request, "Your inquiry was sent."); return redirect("home")
    return render(request, "core/inquiry.html", {"form": form})
