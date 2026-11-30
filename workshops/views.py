
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Workshop
from .forms import WorkshopForm


# Display all workshops
def home(request):
    workshops = Workshop.objects.all().order_by('session_date')

    return render(request, 'workshops/home.html', {
        'workshops': workshops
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
