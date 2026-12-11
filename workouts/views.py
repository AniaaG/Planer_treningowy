from django.shortcuts import render
from .models import Workout
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required
def workout_list(request):
    workouts=Workout.objects.filter(autor=request.user)
    return render(request, 'workouts/workout_list.html', {'workouts': workouts})