from django import template
from App_Order.models import Order

register = template.Library()


@register.filter
def cart_total(user):
    order = Order.objects.filter(user=user, ordered=False)
    if order.exists():
        count = 0
        for order_item in order[0].orderitems.all():
            count += order_item.quantity
        return count
    else:
        return 0