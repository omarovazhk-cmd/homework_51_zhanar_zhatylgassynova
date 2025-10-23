from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .cat import Cat

cat_instance = None

def index_view (request):
    global cat_instance
    if request.method == "POST":
        name = request.POST.get("name")
        cat_instance = Cat(name)
        return redirect('cat_stats')
    return render(request, 'index.html')

def cat_stats_view(request):
    global cat_instance

    if cat_instance is None:
        return redirect('index')

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "feed":
            cat_instance.feed()
        elif action == "play":
            cat_instance.play()
        elif action == "sleep":
            cat_instance.sleep()
        return redirect('cat_stats')

    context = {
        "cat": cat_instance,
        "avatar": cat_instance.avatar,
        "is_sleeping": cat_instance.is_sleeping,
    }
    return render(request, "cat_stats.html", context)
