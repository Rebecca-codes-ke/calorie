from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.utils import timezone
from .models import FoodItem
from datetime import date
# Create your views here.

def index(request):
    #Home page showing today's food items and total calories
    today = timezone.now().date()
    today_foods = FoodItem.objects.filter(date_added__date=today)
    total_calories = sum(food.calories for food in today_foods)
    
    context = {
        'today_foods': today_foods,
        'total_calories': total_calories,
        'today': today
    }
    return render(request, 'calorieapp/index.html', context)

def add_food(request):
    #Add new food item
    if request.method == 'POST':
        name = request.POST.get('name')
        calories = request.POST.get('calories')
        
        if name and calories:
            FoodItem.objects.create(
                name=name,
                calories=int(calories)
            )
            return redirect('index')
    
    return render(request, 'calorieapp/add_food.html')

def food_list(request):
    #View all food items
    foods = FoodItem.objects.all()
    return render(request, 'calorieapp/food_list.html', {'foods': foods})

def delete_food(request, food_id):
    #Delete a food item
    food = get_object_or_404(FoodItem, id=food_id)
    food.delete()
    return redirect('food_list')

def reset_calories(request):
    #Reset today's calories by deleting all today's food items
    today = timezone.now().date()
    FoodItem.objects.filter(date_added__date=today).delete()
    return redirect('index')