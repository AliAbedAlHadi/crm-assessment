import django_filters
from .models import Lead

class LeadFilter(django_filters.FilterSet):
    created_at_after = django_filters.DateFilter(field_name="created_at", lookup_expr="gte")
    created_at_before = django_filters.DateFilter(field_name="created_at", lookup_expr="lte")

    class Meta:
        model = Lead
        fields = {
            "status": ["exact"],
            "owner": ["exact"],
        }
