from django.shortcuts import render

def demo(request):
    return render(request, "demo1.html")


def demo2(request):
    return render(request, "demo2.html")
