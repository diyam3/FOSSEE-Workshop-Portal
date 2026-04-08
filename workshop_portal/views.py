from django.shortcuts import render
from workshop_app.models import Workshop, WorkshopType
from django.utils import timezone
from django.db.models.functions import TruncMonth
from django.db.models import Count

def index(request):
    total_workshops = Workshop.objects.count()
    upcoming_workshops = Workshop.objects.filter(date__gte=timezone.now()).count()
    total_types = WorkshopType.objects.count()

    # 📊 Chart data (workshops per month)
    data = (
        Workshop.objects
        .annotate(month=TruncMonth('date'))
        .values('month')
        .annotate(count=Count('id'))
        .order_by('month')
    )

    labels = [d['month'].strftime("%b %Y") for d in data]
    counts = [d['count'] for d in data]

    context = {
        "total_workshops": total_workshops,
        "upcoming_workshops": upcoming_workshops,
        "total_types": total_types,
        "labels": labels,
        "counts": counts,
    }

    return render(request, "workshop_app/dashboard.html", context)