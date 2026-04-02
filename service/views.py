from django.shortcuts import render,get_object_or_404,redirect
from .models import traiteurs
from .forms import ContactForm
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm


# Create your views here.
def liste_trateurs(request):
    traiteurs_list = traiteurs.objects.all()
    context = {'liste': traiteurs_list}
    return render(request,'liste.html',context)
    
def detail_traiteur(request, id):
    traiteur = get_object_or_404(traiteurs,id = id)
    context = {
        'traiteur': traiteur
    }

    return render(request,'detail.html',context)

def Contact_view(request):
    message = None
    form= ContactForm(request.POST)

    if request.method == 'POST':
        if form.is_valid():
          
            form.save()
            form = ContactForm()
            
          
            return redirect('traiteur')
            

        else:
            # form = ContactForm()
            print(form.errors)

    context = {
        'form': form,
        'page_title': 'Inscription'
    }
    return render(request, 'add_traiteur.html/',context)

# def SignupForm(request):
#     if request.method == 'POST':
#         form = UserCreationForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('login')
#     else:
#         form = UserCreationForm()

#     return render(request, 'registration/signup.html', {'form': form})





