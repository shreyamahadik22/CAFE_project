from django.shortcuts import get_object_or_404, redirect, render

from .forms import CafeForm
from .models import Cafe


def cafe_list(request):
    cafes = Cafe.objects.order_by('name')
    return render(request, 'cafe_list.html', {'cafes': cafes})


def cafe_page(request, pk):
    cafe = get_object_or_404(Cafe, pk=pk)
    return render(request, 'cafe_page.html', {'cafe': cafe})


def cafe_add(request):
    if request.method == 'POST':
        form = CafeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('cafe-list')
    else:
        form = CafeForm()

    return render(request, 'cafe_add.html', {'form': form})


def cafe_update(request, pk):
    cafe = get_object_or_404(Cafe, pk=pk)
    if request.method == 'POST':
        form = CafeForm(request.POST, instance=cafe)
        if form.is_valid():
            form.save()
            return redirect('cafe-list')
    else:
        form = CafeForm(instance=cafe)

    return render(request, 'cafe_update.html', {
        'cafe': cafe,
        'form': form,
    })


def cafe_delete(request, pk):
    cafe = get_object_or_404(Cafe, pk=pk)
    if request.method == 'POST':
        cafe.delete()
        return redirect('cafe-list')

    return render(request, 'cafe_delete.html', {'cafe': cafe})


def cafe_details(request):
    cafe = Cafe.objects.first()

    if request.method == 'POST':
        form = CafeForm(request.POST, instance=cafe)
        if form.is_valid():
            form.save()
            return redirect('cafe-details')
    else:
        form = CafeForm(instance=cafe)

    return render(request, 'cafe/details.html', {
        'cafe': cafe,
        'form': form,
    })
