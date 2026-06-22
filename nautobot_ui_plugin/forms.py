"""Forms for the Nautobot UI plugin (Nautobot 3.x)."""

from django import forms
from nautobot.apps.forms import (
    BootstrapMixin,
    DynamicModelChoiceField,
    DynamicModelMultipleChoiceField,
)
from nautobot.dcim.models import Device, Location, RackGroup
from nautobot.extras.models import Role, Tag
from nautobot.ipam.models import VLAN
from nautobot.tenancy.models import Tenant, TenantGroup

from .models import NautobotSavedTopology


class TopologyFilterForm(BootstrapMixin, forms.Form):
    model = Device

    device_id = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(),
        to_field_name="id",
        required=False,
        null_option="None",
        label="Device",
    )
    role_id = DynamicModelMultipleChoiceField(
        queryset=Role.objects.all(),
        to_field_name="id",
        required=False,
        null_option="None",
        label="Device Role",
    )
    rack_group_id = DynamicModelMultipleChoiceField(
        queryset=RackGroup.objects.all(),
        required=False,
        to_field_name="id",
        null_option="None",
        label="Rack Group",
    )
    location_id = DynamicModelMultipleChoiceField(
        queryset=Location.objects.all(),
        required=False,
        to_field_name="id",
        null_option="None",
        label="Location",
    )
    vlan_id = DynamicModelChoiceField(
        queryset=VLAN.objects.all(),
        required=False,
        to_field_name="id",
        null_option="None",
        label="VLAN",
    )
    tenant_id = DynamicModelMultipleChoiceField(
        queryset=Tenant.objects.all(),
        required=False,
        to_field_name="id",
        null_option="None",
        label="Tenant",
    )
    tenant_group_id = DynamicModelMultipleChoiceField(
        queryset=TenantGroup.objects.all(),
        required=False,
        to_field_name="id",
        null_option="None",
        label="Tenant Group",
    )
    tag_id = DynamicModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        required=False,
        to_field_name="id",
        null_option="None",
        label="Tag",
    )


class LoadNautobotSavedTopologyFilterForm(BootstrapMixin, forms.Form):
    model = NautobotSavedTopology

    saved_topology_id = forms.ModelChoiceField(
        queryset=None,
        to_field_name="id",
        required=True,
    )

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
        self.fields["saved_topology_id"].queryset = NautobotSavedTopology.objects.filter(created_by=user)
