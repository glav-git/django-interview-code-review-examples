from django.db import models
from decimal import Decimal

class Order(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    status = models.CharField(max_length=20)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_total(self):
        total = 0
        for item in self.items.all():
            total += item.price * item.quantity
        self.total = total
        self.save()

    def process_payment(self, payment_method):
        # Process payment
        payment_gateway = PaymentGateway()
        result = payment_gateway.charge(self.total, payment_method)

        if result['success']:
            self.status = 'paid'
            self.save()

            # Send confirmation email
            send_mail(
                'Order Confirmation',
                f'Your order {self.id} has been confirmed',
                'noreply@example.com',
                [self.user.email]
            )

            # Update inventory
            for item in self.items.all():
                product = item.product
                product.stock -= item.quantity
                product.save()

        return result
