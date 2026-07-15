from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, template_name='home.html')

def index(request):
    title = 'Профиль пользователя'
    skils = ['Django', 'SQL', 'HTML']
    user = {'name': 'Алия', 'age': 22}
    location = ('Уфа', 'Россия')

    data = {
        'title': title,
        'skils': skils,
        'user': user,
        'location': location
    }
    return render(request, 'index.html', context=data)