from django.shortcuts import render, redirect
from .models import Person

def index(request):
    data = Person.objects.all()
    return render(request, 'index.html', {'data': data})

def form_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')

        Person.objects.create(
            name=name,
            age=age,
            email=email
        )
        return redirect('index')

    return render(request, 'form.html')


# 👇 เพิ่มลบ
def delete(request, id):
    person = Person.objects.get(id=id)
    person.delete()
    return redirect('index')