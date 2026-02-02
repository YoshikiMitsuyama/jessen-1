import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Schedule


def index(request):
    return render(request, 'calendar_app/index.html')


def get_events(request):
    events = Schedule.objects.all()
    data = [{
        'id': e.id,
        'title': f"{'✅' if e.is_completed else ''} {e.title}",
        'start': e.start_time.isoformat(),
        'end': e.end_time.isoformat(),
        'backgroundColor': e.color,
        'borderColor': e.color,
        'extendedProps': {'location': e.location or '', 'is_completed': e.is_completed}
    } for e in events]
    return JsonResponse(data, safe=False)


@csrf_exempt
def update_event(request):
    data = json.loads(request.body)
    event, _ = Schedule.objects.update_or_create(
        id=data.get('id') if data.get('id') else None,
        defaults={
            'title': data.get('title'),
            'start_time': data.get('start'),
            'end_time': data.get('end'),
            'location': data.get('location'),
            'color': data.get('color'),
            'is_completed': data.get('is_completed', False),
        }
    )
    return JsonResponse({'status': 'success'})


@csrf_exempt
def delete_event(request):
    data = json.loads(request.body)
    Schedule.objects.filter(id=data.get('id')).delete()
    return JsonResponse({'status': 'success'})
