from rest_framework import viewsets
from rest_framework.decorators import action
from django.db.models import Q

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def list(self, request):
        products = Product.objects.all()

        # Filter by category
        category = request.GET.get('category')
        if category:
            products = products.filter(category=category)

        # Search
        search = request.GET.get('search')
        if search:
            products = products.filter(
                Q(name__contains=search) |
                Q(description__contains=search)
            )

        # Sort
        sort = request.GET.get('sort')
        if sort:
            products = products.order_by(sort)

        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def update_stock(self, request, pk=None):
        product = self.get_object()
        new_stock = request.data.get('stock')
        product.stock = new_stock
        product.save()
        return Response({'status': 'stock updated'})
