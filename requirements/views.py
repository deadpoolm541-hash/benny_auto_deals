from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Requirement, Customer
from .forms import RequirementForm

def dashboard(request):
    query = request.GET.get('q', '')
    requirements = Requirement.objects.filter(status='Active').order_by('-id')
    
    if query:
        requirements = requirements.filter(
            Q(brand__icontains=query) |
            Q(model__icontains=query) |
            Q(fuel__icontains=query) |
            Q(transmission__icontains=query) |
            Q(customer__name__icontains=query)
        )

    context = {
        'requirements': requirements,
        'query': query,
    }
    return render(request, 'requirements/dashboard.html', context)

def add_requirement(request):
    if request.method == 'POST':
        form = RequirementForm(request.POST)
        if form.is_valid():
            customer_name = form.cleaned_data['customer_name']
            customer_phone = form.cleaned_data['customer_phone']
            
            customer, created = Customer.objects.get_or_create(
                phone=customer_phone,
                defaults={'name': customer_name}
            )
            
            # Update name if changed
            if not created and customer.name != customer_name:
                customer.name = customer_name
                customer.save()
            
            requirement = form.save(commit=False)
            requirement.customer = customer
            requirement.save()
            return redirect('dashboard')
    else:
        form = RequirementForm()
    
    return render(request, 'requirements/form.html', {'form': form, 'title': 'Add Requirement'})

def edit_requirement(request, pk):
    requirement = get_object_or_404(Requirement, pk=pk)
    
    if request.method == 'POST':
        form = RequirementForm(request.POST, instance=requirement)
        if form.is_valid():
            customer_name = form.cleaned_data['customer_name']
            customer_phone = form.cleaned_data['customer_phone']
            
            customer = requirement.customer
            customer.name = customer_name
            customer.phone = customer_phone
            customer.save()
            
            form.save()
            return redirect('dashboard')
    else:
        form = RequirementForm(instance=requirement, initial={
            'customer_name': requirement.customer.name,
            'customer_phone': requirement.customer.phone
        })
    
    return render(request, 'requirements/form.html', {'form': form, 'title': 'Edit Requirement'})

def mark_fulfilled(request, pk):
    requirement = get_object_or_404(Requirement, pk=pk)
    if request.method == 'POST':
        requirement.status = 'Fulfilled'
        requirement.save()
    return redirect('dashboard')
