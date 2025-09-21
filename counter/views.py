from django.shortcuts import render
from .models import VisitorLog
from django.utils import timezone
from django.db.models import Count
from datetime import timedelta
from django.contrib.auth.decorators import login_required
def homepage(request):
    session_key = request.session.session_key
    if not session_key:
        request.session.create()
        session_key = request.session.session_key

    today = timezone.now().date()

    already_logged = VisitorLog.objects.filter(session_key=session_key, timestamp__date=today).exists()
    if not already_logged:
        VisitorLog.objects.create(session_key=session_key)

    total_today = VisitorLog.objects.filter(timestamp__date=today).count()
    total_all = VisitorLog.objects.all().count()

    # Get last 7 days
    last_7_days = [today - timedelta(days=i) for i in range(6, -1, -1)]
    labels = [day.strftime('%Y-%m-%d') for day in last_7_days]

    data = []
    for day in last_7_days:
        count = VisitorLog.objects.filter(timestamp__date=day).count()
        data.append(count)

    return render(request, 'counter/home.html', {
        'total_today': total_today,
        'total_all': total_all,
        'labels': labels,
        'data': data,
    })

