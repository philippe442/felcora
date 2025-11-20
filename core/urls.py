from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    space_list,
    space_detail,
    space_create,
    register,
    add_tag_to_space,
    remove_tag_from_space,
    NFCTagViewSet,
    SpaceViewSet,
)

router = DefaultRouter()
router.register(r'tags', NFCTagViewSet)
router.register(r'spaces', SpaceViewSet)

app_name = 'core'

urlpatterns = [
    # URLs pour l'API
    path('api/', include(router.urls)),
    # URLs pour les vues HTML
    path('', space_list, name='space_list'),
    path('register/', register, name='register'),
    path('create/', space_create, name='space_create'),
    path('<int:space_id>/', space_detail, name='space_detail'),
    path('<int:space_id>/add-tag/', add_tag_to_space, name='add_tag_to_space'),
    path('<int:space_id>/remove-tag/<int:tag_id>/', remove_tag_from_space, name='remove_tag_from_space'),
]
