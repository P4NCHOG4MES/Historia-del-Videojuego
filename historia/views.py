from django.shortcuts import render

def inicio(request):
    context = {
        'page_name': 'inicio',
        'anterior': None,   
        'siguiente': 'pioneros'
    }
    return render(request, 'historia/inicio.html', context)

# 1
def pioneros(request):
    context = {
        'page_name': 'pioneros',
        'anterior': 'inicio',    
        'siguiente': 'arcade'  
    }
    return render(request, 'historia/pioneros.html', context)

# 2
def arcade(request):
    context = {
        'page_name': 'arcade',
        'anterior': 'pioneros',
        'siguiente': 'crisis_rescate'
    }
    return render(request, 'historia/arcade.html', context)

# 3
def crisis_rescate(request):
    context = {
        'page_name': 'crisis_rescate',
        'anterior': 'arcade',
        'siguiente': 'portatil'
    }
    return render(request, 'historia/crisis_rescate.html', context)

# 4
def portatil(request):
    context = {
        'page_name': 'portatil',
        'anterior': 'crisis_rescate',
        'siguiente': 'guerra_consolas'
    }
    return render(request, 'historia/portatil.html', context)

# 5
def guerra_consolas(request):
    context = {
        'page_name': 'guerra_consolas',
        'anterior': 'portatil',
        'siguiente': 'revolucion_3d'
    }
    return render(request, 'historia/guerra_consolas.html', context)

# 6
def revolucion_3d(request):
    context = {
        'page_name': 'revolucion_3d',
        'anterior': 'guerra_consolas',
        'siguiente': 'pc_gaming'
    }
    return render(request, 'historia/revolucion_3d.html', context)

# 7
def pc_gaming(request):
    context = {
        'page_name': 'pc_gaming',
        'anterior': 'revolucion_3d',
        'siguiente': 'era_conectada'
    }
    return render(request, 'historia/pc_gaming.html', context)

# 8
def era_conectada(request):
    context = {
        'page_name': 'era_conectada',
        'anterior': 'pc_gaming',
        'siguiente': 'era_moderna'
    }
    return render(request, 'historia/era_conectada.html', context)

# 9
def era_moderna(request):
    context = {
        'page_name': 'era_moderna',
        'anterior': 'era_conectada',
        'siguiente': None  
    }
    return render(request, 'historia/era_moderna.html', context)