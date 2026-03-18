from django.shortcuts import get_object_or_404, render, redirect
from .models import Snack, Category, Order
from django.contrib.auth.decorators import login_required
from .forms import SnackForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

# Create your views here.

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


def menu_view(request):
    all_snacks = Snack.objects.filter(is_available=True)
    categories = Category.objects.all()
    
    context = {
        'snacks': all_snacks,
        'categories': categories,
    }
    
    return render(request, 'snacks/menu.html', context)
    
@login_required
def dashboard_view(request):
    all_snacks = Snack.objects.all()
    return render(request, 'snacks/dashboard.html', {'snacks': all_snacks})

@login_required
def add_snack(request):
    
    if request.method == 'POST':
        form = SnackForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = SnackForm()
    return render(request, 'snacks/snack_form.html', {'form': form})

@login_required
def edit_snacks(request, pk):
    snack = Snack.objects.get(pk=pk)
    if request.method == 'POST':
        form = SnackForm(request.POST,request.FILES, instance=snack)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = SnackForm(instance=snack)
    return render(request, 'snacks/snack_form.html', {'form': form})


@login_required
def delete_snack(request,pk):
    snack = get_object_or_404(Snack, pk=pk)

    if request.method == 'POST':
        snack.delete()
        return redirect('dashboard')
    return render(request, 'snacks/snack_confirm_delete.html', {'snack':snack})



def live_status_view(request):
    preparing_orders = Order.objects.filter(status='Pending').order_by('created_at')
    
    ready_orders = Order.objects.filter(status='Ready').order_by('-created_at')

    context = {
        'preparing': preparing_orders,
        'ready': ready_orders,
    }
    return render(request, 'snacks/live_status.html', context)



# 1. The page where the owner sees active orders
@login_required
def order_dashboard(request):
    active_orders = Order.objects.exclude(status='Completed').order_by('created_at')
    return render(request, 'snacks/order_dashboard.html', {'orders': active_orders})


@login_required
def update_order_status(request, pk, new_status):
    order = get_object_or_404(Order, pk=pk)
    
    valid_statuses = ['Pending', 'Ready', 'Completed']
    if new_status in valid_statuses:
        order.status = new_status
        order.save() 
        
    return redirect('order_dashboard')



def  place_order(request, snack_id):
    snack = get_object_or_404(Snack, pk=snack_id)
    
    last_order = Order.objects.order_by('id').last()
    
    if last_order:
        new_token = last_order.token_number + 1
    else:
        new_token = 101
        
    Order.objects.create(
        token_number = new_token,
        order_details = f" 1x {snack.name}",
        status = 'Pending' 
    )
    
    return render(request, 'snacks/token_success.html', {'token': new_token, 'snack':snack})
























