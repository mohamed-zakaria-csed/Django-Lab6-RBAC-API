from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Item, CustomUser
from .serializers import ItemSerializer, UserSerializer
from .permissions import RoleBasedItemPermission

class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all().order_by('id')
    serializer_class = UserSerializer
    
    permission_classes = [permissions.AllowAny] 
    
    @action(detail=False, methods=['post'], url_path='register')
    def register_user(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({"message": f"User {user.username} registered successfully as {user.role}.",
                         "user_id": user.id}, 
                        status=status.HTTP_201_CREATED)
    
class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = [RoleBasedItemPermission] 

    def perform_create(self, serializer):
        if self.request.user.is_seller() or self.request.user.is_admin():
            serializer.save(seller=self.request.user)
        else:
            raise permissions.exceptions.PermissionDenied("Only Sellers or Admins can create items.")
    
    def get_queryset(self):
        if self.request.user.is_customer() or self.request.user.is_seller():
            return Item.objects.filter(is_available=True)
        
        return Item.objects.all()