# from django.http import HttpResponse
from django.shortcuts import render

DATA = {
    'Omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'Pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'Sandwich': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    'Pizza':{
        'тесто': 250,
        'красный соус': 80,
        'моцарелла': 100,
        'пепперони': 80,
    }
    # можете добавить свои рецепты ;)
}


# Напишите ваш обработчик. Используйте DATA как источник данных
# Результат - render(request, 'calculator/index.html', context)
# В качестве контекста должен быть передан словарь с рецептом:
# context = {
#   'recipe': {
#     'ингредиент1': количество1,
#     'ингредиент2': количество2,
#   }
# }
def main(request):
    context = {
        'data': list(DATA.keys()),
    }
    return render(request, 'calculator/main.html', context)


def create_recipes(request, rec):
    perc = int(request.GET.get("servings", 1))
    data1 = DATA[rec]
    if perc != 1:
        for item in data1:
            data1[item] = data1[item] * int(perc)

    context = {
        'recipe': data1,
    }
    return render(request, 'calculator/index.html', context)
