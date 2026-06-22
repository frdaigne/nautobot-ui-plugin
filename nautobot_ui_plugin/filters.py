"""FilterSet for the Nautobot UI plugin (Nautobot 3.x)."""

import django_filters
from nautobot.apps.filters import TreeNodeMultipleChoiceFilter
from nautobot.dcim.models import Device, Location, RackGroup
from nautobot.extras.models import Role, Tag
from nautobot.tenancy.models import Tenant, TenantGroup


class TopologyFilterSet(django_filters.FilterSet):
    device_id = django_filters.ModelMultipleChoiceFilter(
        queryset=Device.objects.all(),
        to_field_name="id",
        field_name="id",
        label="Device (ID)",
    )
    role_id = django_filters.ModelMultipleChoiceFilter(
        queryset=Role.objects.all(),
        label="Device Role (ID)",
    )
    rack_group_id = TreeNodeMultipleChoiceFilter(
        queryset=RackGroup.objects.all(),
        label="RackGroup (ID)",
        field_name="rack__rack_group",
        lookup_expr="in",
    )
    location_id = django_filters.ModelMultipleChoiceFilter(
        queryset=Location.objects.all(),
        label="Location (ID)",
    )
    tenant_id = django_filters.ModelMultipleChoiceFilter(
        queryset=Tenant.objects.all(),
        label="Tenant (ID)",
        field_name="tenant",
    )
    tenant_group_id = TreeNodeMultipleChoiceFilter(
        queryset=TenantGroup.objects.all(),
        label="TenantGroup (ID)",
        field_name="tenant__tenant_group",
        lookup_expr="in",
    )
    tag_id = django_filters.ModelMultipleChoiceFilter(
        queryset=Tag.objects.all(),
        label="Tag (ID)",
        field_name="tags",
    )

    class Meta:
        model = Device
        fields = ["id", "name"]
