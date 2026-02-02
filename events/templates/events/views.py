from django.shortcuts import render

def all_events_page(request):
    return render(request, "events/event.html")