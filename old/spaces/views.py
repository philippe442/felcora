from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Space
from tags.models import Tag
from core.nfc_utils import get_nfc_uid
from .forms import SpaceForm

@login_required
def space_list(request):
    spaces = Space.objects.filter(owner=request.user)
    return render(request, 'spaces/space_list.html', {'spaces': spaces})

@login_required
def space_detail(request, space_id):
    space = Space.objects.get(id=space_id, owner=request.user)
    return render(request, 'spaces/space_detail.html', {'space': space})

@login_required
def space_create(request):  # Nom de la fonction aligné avec l'URL
    if request.method == 'POST':
        form = SpaceForm(request.POST)
        if form.is_valid():
            space = form.save(commit=False)
            space.owner = request.user
            space.save()
            return redirect('spaces:space_detail', space_id=space.id)  # Utilise le namespace
    else:
        form = SpaceForm()
    return render(request, 'spaces/space_create.html', {'form': form})

@login_required
def add_tag_to_space(request, space_id):
    space = Space.objects.get(id=space_id, owner=request.user)
    uid = get_nfc_uid()
    if uid:
        try:
            tag = Tag.objects.get(uid=uid, owner=request.user)
            space.tags.add(tag)
            messages.success(request, f"Tag {tag.name} ajouté avec succès !")
        except Tag.DoesNotExist:
            messages.error(request, "Ce tag ne vous appartient pas.")
    else:
        messages.error(request, "Aucun tag détecté.")
    return redirect('spaces:space_detail', space_id=space.id)

def remove_tag_from_space(request, space_id, tag_id):
    space = get_object_or_404(Space, id=space_id, owner=request.user)
    tag = get_object_or_404(Tag, id=tag_id, owner=request.user)
    space.tags.remove(tag)
    messages.success(request, f"Tag {tag.name} supprimé de l'espace.")
    return redirect('spaces:space_detail', space_id=space.id)