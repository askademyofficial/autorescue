from django.contrib.auth.decorators import login_required
from django.shortcuts import render


from .models import (
    MechanicShop,
    Vehicle,
    RepairRequest
)


@login_required
def dashboard(request):

    if request.user.user_type == 'mechanic':
        shop = MechanicShop.objects.filter(user=request.user).first()
        requests = RepairRequest.objects.filter(mechanic__user=request.user)

        context = {
            'shop': shop,
            'total_requests': requests.count(),
            'pending_requests': requests.filter(status='pending').count(),
            'accepted_requests': requests.filter(status='accepted').count(),
            'completed_requests': requests.filter(status='completed').count(),
            'recent_requests': requests.order_by('-created_at')[:5],
        }

        return render(request, 'rescue/mechanic_dashboard.html', context)

    vehicles = Vehicle.objects.filter(owner=request.user)
    requests = RepairRequest.objects.filter(owner=request.user)

    context = {
        'total_vehicles': vehicles.count(),
        'total_requests': requests.count(),
        'pending_requests': requests.filter(status='pending').count(),
        'completed_requests': requests.filter(status='completed').count(),
        'recent_requests': requests.order_by('-created_at')[:5],
    }

    return render(request, 'rescue/owner_dashboard.html', context)


def home(request):
    return render(request, 'rescue/home.html')