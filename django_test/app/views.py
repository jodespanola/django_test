from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Court, Schedule

@login_required
def scheduler(request):
    if (request.method == 'POST'):
        court_id = request.POST.get('court')
        title = request.POST.get('title')
        start_time = request.POST.get('start_time')
        end_time = request.POST.get('end_time')
        notes = request.POST.get('notes')

        court = Court.objects.get(id=court_id)

        Schedule.objects.create(
            title=title,
            court=court,
            start_time=start_time,
            end_time=end_time,
            user=request.user,
            notes=notes
        )

        return redirect('scheduler')

    courts = Court.objects.prefetch_related('schedule')

    context = {
        "courts": courts
    }

    return render(request, "scheduler.html", context)