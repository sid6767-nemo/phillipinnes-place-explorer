from django.shortcuts import render, get_object_or_404
from .models import Place


def place_list(request):
    query = request.GET.get('q', '').strip()
    places = Place.objects.all().order_by('name')

    if query:
        places = places.filter(name__icontains=query)

    return render(request, 'places/place_list.html', {
        'places': places,
        'query': query,
    })


def place_detail(request, place_id):
    place = get_object_or_404(Place, id=place_id)
    return render(request, 'places/place_detail.html', {
        'place': place,
    })