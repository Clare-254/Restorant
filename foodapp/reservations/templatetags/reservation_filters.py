from django import template

register = template.Library()

@register.filter
def make_range(start, end):
    """
    Returns a range of numbers from start to end (inclusive).
    Usage: {% for i in 1|make_range:20 %}
    """
    return range(start, end + 1)
