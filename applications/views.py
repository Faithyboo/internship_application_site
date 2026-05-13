from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

from .models import Application
from .forms import ApplicationForm


# =========================
# APPLY FOR INTERNSHIP
# =========================
@login_required
def apply(request):
    # Prevent staff/admin accounts from applying as students
    if request.user.is_staff:
        messages.error(request, 'Admin accounts cannot apply for internships.')
        return redirect('dashboard')


    if hasattr(request.user, 'application'):
        return redirect('status')

    if request.method == 'POST':

        form = ApplicationForm(request.POST, request.FILES)

        if form.is_valid():

            application = form.save(commit=False)
            application.user = request.user
            application.save()

            messages.success(request, 'Application submitted successfully!')

            return redirect('status')

    else:
        form = ApplicationForm()

    return render(request, 'applications/apply.html', {'form': form})


# =========================
# APPLICATION STATUS
# =========================
@login_required
def status(request):

    try:
        application = request.user.application

    except Application.DoesNotExist:
        return redirect('apply')

    return render(request, 'applications/status.html', {
        'application': application
    })


# =========================
# ADMIN DASHBOARD
# =========================
@staff_member_required
def dashboard(request):

    total = Application.objects.count()

    pending = Application.objects.filter(
        status='Pending'
    ).count()

    approved = Application.objects.filter(
        status='Approved'
    ).count()

    rejected = Application.objects.filter(
        status='Rejected'
    ).count()

    applications = Application.objects.select_related('user', 'user__profile').order_by('-created_at')

    context = {
        'total': total,
        'pending': pending,
        'approved': approved,
        'rejected': rejected,
        'applications': applications,
    }

    return render(request, 'applications/dashboard.html', context)


# =========================
# APPLICATION LIST
# =========================
@staff_member_required
def application_list(request):

    applications = Application.objects.all()

    domain = request.GET.get('domain')
    status_filter = request.GET.get('status')
    search = request.GET.get('search')

    if domain:
        applications = applications.filter(
            internship_domain=domain
        )

    if status_filter:
        applications = applications.filter(
            status=status_filter
        )

    if search:
        applications = applications.filter(
            full_name__icontains=search
        )

    return render(request, 'applications/list.html', {
        'applications': applications
    })


# =========================
# APPROVE APPLICATION
# =========================
@staff_member_required
def approve_application(request, pk):

    application = get_object_or_404(Application, pk=pk)

    application.status = 'Approved'
    application.save()

    messages.success(request, 'Application approved successfully!')

    return redirect('application_list')


# =========================
# REJECT APPLICATION
# =========================
@staff_member_required
def reject_application(request, pk):

    application = get_object_or_404(Application, pk=pk)

    application.status = 'Rejected'
    application.save()

    messages.success(request, 'Application rejected successfully!')

    return redirect('application_list')


# =========================
# DELETE APPLICATION
# =========================
@staff_member_required
def delete_application(request, pk):

    application = get_object_or_404(Application, pk=pk)

    application.delete()

    messages.success(request, 'Application deleted successfully!')

    return redirect('application_list')