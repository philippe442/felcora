from django.conf import settings
from rest_framework import viewsets
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils.translation import activate, get_language
from django.http import HttpResponseRedirect
from .models import NFCTag, Space
from .serializers import NFCTagSerializer, SpaceSerializer
from .forms import SpaceForm
from .nfc_utils import get_nfc_uid
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm

# API ViewSets
class NFCTagViewSet(viewsets.ModelViewSet):
    queryset = NFCTag.objects.all()
    serializer_class = NFCTagSerializer

class SpaceViewSet(viewsets.ModelViewSet):
    queryset = Space.objects.all()
    serializer_class = SpaceSerializer

# Vues HTML
# core/views.py
from django.utils.translation import activate, get_language
from django.http import HttpResponseRedirect

def home(request):
    # Changement de langue
    if request.method == 'POST' and 'language' in request.POST:
        new_language = request.POST['language']
        current_path = request.POST.get('next', '/')

        # Supprime TOUS les préfixes de langue existants (ex: "/fr/spaces/" → "spaces/")
        for lang_code, _ in settings.LANGUAGES:
            if current_path.startswith(f'/{lang_code}/'):
                current_path = current_path[len(lang_code) + 1:]  # +1 pour le "/"
                break

        # Construit l'URL finale (ex: "/it/" ou "/it/spaces/")
        if current_path == '/':
            redirect_url = f'/{new_language}/'
        else:
            redirect_url = f'/{new_language}/{current_path.lstrip("/")}/' if current_path else f'/{new_language}/'

        activate(new_language)
        return HttpResponseRedirect(redirect_url)

    # Redirection si connecté
    if request.user.is_authenticated:
        return redirect('core:space_list')

    return render(request, 'home.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def space_list(request):
    spaces = Space.objects.filter(owner=request.user)
    return render(request, 'spaces/space_list.html', {'spaces': spaces})

@login_required
def space_detail(request, space_id):
    space = get_object_or_404(Space, id=space_id, owner=request.user)
    return render(request, 'spaces/space_detail.html', {'space': space})

@login_required
def space_create(request):
    if request.method == 'POST':
        form = SpaceForm(request.POST)
        if form.is_valid():
            space = form.save(commit=False)
            space.owner = request.user
            space.save()
            return redirect('core:space_detail', space_id=space.id)
    else:
        form = SpaceForm()
    return render(request, 'spaces/space_create.html', {'form': form})

@login_required
def add_tag_to_space(request, space_id):
    space = get_object_or_404(Space, id=space_id, owner=request.user)
    uid = get_nfc_uid()
    if uid:
        # Crée le tag s'il n'existe pas, ou récupère-le
        tag, created = NFCTag.objects.get_or_create(
            uid=uid,
            defaults={'name': f"Tag {uid[-4:]}", 'owner': request.user}
        )
        space.tags.add(tag)
        if created:
            messages.success(request, f"Nouveau tag {tag.name} créé et ajouté !")
        else:
            messages.success(request, f"Tag {tag.name} ajouté avec succès !")
    else:
        messages.error(request, "Aucun tag détecté.")
    return redirect('core:space_detail', space_id=space.id)

@login_required
def remove_tag_from_space(request, space_id, tag_id):
    space = get_object_or_404(Space, id=space_id, owner=request.user)
    tag = get_object_or_404(NFCTag, id=tag_id, owner=request.user)
    space.tags.remove(tag)
    messages.success(request, f"Tag {tag.name} supprimé de l'espace.")
    return redirect('core:space_detail', space_id=space.id)
