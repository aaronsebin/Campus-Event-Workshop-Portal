
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Workshop
from .forms import WorkshopForm

from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from .forms import SignupForm
from .models import Profile

from django.contrib.auth.decorators import login_required
from .forms import ProfileForm

from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger


# Display all workshops
# Display all workshops with pagination
def home(request):

    workshops = Workshop.objects.all().order_by('session_date')

    paginator = Paginator(workshops, 5)

    page_number = request.GET.get('page')

    try:
        page_obj = paginator.page(page_number)

    except PageNotAnInteger:
        page_obj = paginator.page(1)

    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    return render(request, 'workshops/home.html', {
        'page_obj': page_obj,
        'workshops': page_obj,
    })


# Display individual workshop details
def workshop_detail(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)

    return render(request, 'workshops/workshop_detail.html', {
        'workshop': workshop
    })


# Create a new workshop
@login_required
def workshop_create(request):

    if request.method == 'POST':
        form = WorkshopForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Workshop created successfully!')
            return redirect('home')

    else:
        form = WorkshopForm()

    return render(request, 'workshops/workshop_form.html', {
        'form': form,
        'title': 'Create Workshop'
    })


# Update an existing workshop
@login_required
def workshop_update(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)

    if request.method == 'POST':
        form = WorkshopForm(request.POST, instance=workshop)

        if form.is_valid():
            form.save()
            messages.success(request, 'Workshop updated successfully!')
            return redirect('workshop_detail', pk=workshop.pk)

    else:
        form = WorkshopForm(instance=workshop)

    return render(request, 'workshops/workshop_form.html', {
        'form': form,
        'title': 'Update Workshop'
    })


# Delete a workshop
@login_required
def workshop_delete(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)

    if request.method == 'POST':
        workshop.delete()
        messages.success(request, 'Workshop deleted successfully!')
        return redirect('home')

    return render(request, 'workshops/workshop_confirm_delete.html', {
        'workshop': workshop
    })


# Student Signup
def signup(request):

    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()

            # Automatically create student profile
            Profile.objects.create(user=user)

            login(request, user)

            messages.success(
                request,
                'Account created successfully!'
            )

            return redirect('home')

    else:
        form = SignupForm()

    return render(request, 'workshops/signup.html', {
        'form': form
    })


# User Login
def user_login(request):

    if request.method == 'POST':
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(
                request,
                'Welcome back!'
            )

            return redirect('home')

        else:
            messages.error(
                request,
                'Invalid username or password.'
            )

    else:
        form = AuthenticationForm()

    return render(request, 'workshops/login.html', {
        'form': form
    })


# User Logout
def user_logout(request):

    if request.method == 'POST':
        logout(request)

        messages.success(
            request,
            'You have been logged out successfully.'
        )

    return redirect('home')

# View and update profile picture
@login_required
def profile_update(request):

    profile = get_object_or_404(Profile, user=request.user)

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            old_picture = profile.profile_picture
            updated_profile = form.save()

            # Delete old picture when replaced
            if old_picture and old_picture != updated_profile.profile_picture:
                old_picture.delete(save=False)

            messages.success(
                request,
                'Profile picture updated successfully!'
            )

            return redirect('profile_update')

    else:
        form = ProfileForm(instance=profile)

    return render(request, 'workshops/profile.html', {
        'form': form,
        'profile': profile
    })


# Remove profile picture
@login_required
def profile_remove(request):

    if request.method == 'POST':
        profile = get_object_or_404(Profile, user=request.user)

        if profile.profile_picture:
            profile.profile_picture.delete(save=True)

            messages.success(
                request,
                'Profile picture removed successfully!'
            )
        else:
            messages.info(request, 'No profile picture to remove.')

    return redirect('profile_update')