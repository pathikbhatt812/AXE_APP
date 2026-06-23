from rest_framework import routers

from .viewsets import UserViewSet, ProfileViewSet

app_name = "axe"

router = routers.DefaultRouter()
router.register('axe', UserViewSet)
router.register('profiles', ProfileViewSet)