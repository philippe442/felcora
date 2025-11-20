from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from .nfc_utils import get_nfc_uid
from .models import Tag
from .forms import TagForm
from django.contrib.auth.decorators import login_required

@csrf_exempt
def read_tag(request):
    uid = get_nfc_uid()
    return JsonResponse({'uid': uid})

@csrf_exempt  # Désactive temporairement la protection CSRF pour les tests (à sécuriser en production)
@login_required
def save_tag(request):
    if not request.user.is_authenticated:
        return JsonResponse({'status': 'error', 'message': 'Non connecté'}, status=401)

    uid = get_nfc_uid()
    if not uid:
        return JsonResponse({'status': 'error', 'message': 'Tag non détecté'}, status=400)

    # Récupère ou crée le tag
    tag, created = Tag.objects.get_or_create(
        uid=uid,
        defaults={'owner': request.user}
    )

    if request.method == 'POST':
        form = TagForm(request.POST, instance=tag)
        if form.is_valid():
            form.save()
            return JsonResponse({'status': 'success', 'uid': uid, 'tag_id': tag.id})
    else:
        form = TagForm(instance=tag)

    return render(request, 'tags/save_tag.html', {'form': form, 'tag': tag})

def save_tag_form(request):
    return render(request, 'tags/save_tag.html')
