from django.shortcuts import render
import random 

def dice(request):
    rand_num = random.randint(1, 6)
    context = {
        'rand_num': rand_num,
    }

    return render(request, "dice.html", context)
