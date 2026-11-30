
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.views.decorators.http import require_POST

from .models import Workshop, Profile
from .forms import WorkshopForm, SignupForm, ProfileForm


# HOME PAGE - READ + PAGINATION
def home(request):

    workshops = Workshop.objects.all().order_by('session_date')

    paginator = Paginator(workshops, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'events/home.html', {
        'page_obj': page_obj
    })


# WORKSHOP DETAILS
def workshop_detail(request, pk):

    workshop = get_object_or_404(Workshop, pk=pk)

    return render(request, 'events/workshop_detail.html', {
        'workshop': workshop
    })


# CREATE WORKSHOP
@login_required
def workshop_create(request):

    if request.method == 'POST':

        form = WorkshopForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(request, "Workshop created successfully!")

            return redirect('home')

    else:

        form = WorkshopForm()

    return render(request, 'events/workshop_form.html', {
        'form': form,
        'title': 'Create Workshop'
    })


# UPDATE WORKSHOP
@login_required
def workshop_update(request, pk):

    workshop = get_object_or_404(Workshop, pk=pk)

    if request.method == 'POST':

        form = WorkshopForm(request.POST, instance=workshop)

        if form.is_valid():

            form.save()

            messages.success(request, "Workshop updated successfully!")

            return redirect('workshop_detail', pk=pk)

    else:

        form = WorkshopForm(instance=workshop)

    return render(request, 'events/workshop_form.html', {
        'form': form,
        'title': 'Update Workshop'
    })


# DELETE WORKSHOP
@login_required
def workshop_delete(request, pk):

    workshop = get_object_or_404(Workshop, pk=pk)

    if request.method == 'POST':

        workshop.delete()

        messages.success(request, "Workshop deleted successfully!")

        return redirect('home')

    return render(request, 'events/workshop_delete.html', {
        'workshop': workshop
    })


# SIGNUP
def signup_view(request):

    if request.method == 'POST':

        form = SignupForm(request.POST)

        if form.is_valid():

            user = form.save()

            Profile.objects.get_or_create(user=user)

            login(request, user)

            messages.success(request, "Account created successfully!")

            return redirect('home')

    else:

        form = SignupForm()

    return render(request, 'registration/signup.html', {
        'form': form
    })


# LOGIN
def login_view(request):

    from django.contrib.auth.forms import AuthenticationForm

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            Profile.objects.get_or_create(user=user)

            messages.success(request, "Login successful!")

            return redirect('home')

    else:

        form = AuthenticationForm()

    return render(request, 'registration/login.html', {
        'form': form
    })


# LOGOUT
@login_required
@require_POST
def logout_view(request):

    logout(request)

    messages.success(request, "You have logged out.")

    return redirect('home')


# PROFILE AND PROFILE IMAGE UPLOAD/REPLACEMENT
@login_required
def profile_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        old_image = profile.image.name

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            updated_profile = form.save()

            if (
                old_image
                and updated_profile.image.name != old_image
            ):
                from django.core.files.storage import default_storage

                if default_storage.exists(old_image):
                    default_storage.delete(old_image)

            messages.success(request, "Profile image updated!")

            return redirect('profile')

    else:

        form = ProfileForm(instance=profile)

    return render(request, 'events/profile.html', {
        'form': form,
        'profile': profile
    })

# Important implementation details:
# - login_required protects workshop creation, update and deletion.
# - get_object_or_404() safely handles invalid workshop IDs.
# - Paginator displays five records per page.
# - get_page() safely handles invalid and out-of-range page numbers.
# - The profile image belongs to the currently logged-in user.
# - The old profile image is deleted after successful replacement.