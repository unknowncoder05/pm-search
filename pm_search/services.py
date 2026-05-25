"""Reusable queryset shaping helpers."""


def apply_default_ordering(*, queryset, default_ordering):
    return queryset.order_by(*default_ordering)
