from django.shortcuts import render

def smiley(request):
    return render(request, 'smiley.html')