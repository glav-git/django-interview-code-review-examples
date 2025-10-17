from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User

class UserOrdersView(APIView):
    def get(self, request, user_id):
        user = User.objects.get(id=user_id)
        orders = user.orders.all()

        result = []
        for order in orders:
            items = []
            for item in order.items.all():
                items.append({
                    'name': item.product.name,
                    'price': item.price,
                    'quantity': item.quantity
                })

            result.append({
                'id': order.id,
                'total': order.total,
                'created_at': order.created_at,
                'items': items
            })

        return Response(result)
