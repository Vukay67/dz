from django.shortcuts import render
import random 

def dice(request):
    rand_num = random.randint(1, 6)
    context = {'rand_num': rand_num,}

    return render(request, "dice.html", context)

def heads_tails(request):
    rand_num2 = random.randint(1, 2)
    context = {'rand_num2': rand_num2,}

    return render(request, "heads_tails.html", context)