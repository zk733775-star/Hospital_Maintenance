from odoo import fields, models


class MaintenanceEquipment(models.Model):
    _name = 'maintenance.equipment'
    _description = 'Hospital Maintenance Equipment'
    _order = 'name'

    name = fields.Char(
        string='Equipment Name',
        required=True,
    )

    equipment_code = fields.Char(
        string='Equipment Code',
        required=True,
        copy=False,
    )

    serial_number = fields.Char(
        string='Serial Number',
    )

    manufacturer = fields.Char(
        string='Manufacturer',
    )

    model_number = fields.Char(
        string='Model Number',
    )

    purchase_date = fields.Date(
        string='Purchase Date',
    )

    warranty_expiry_date = fields.Date(
        string='Warranty Expiry Date',
    )

    equipment_age = fields.Integer(
        string='Equipment Age (Years)',
    )

    location = fields.Char(
        string='Location',
    )

    department = fields.Char(
        string='Department',
    )

    responsible_person = fields.Char(
        string='Responsible Person',
    )

    equipment_cost = fields.Float(
        string='Equipment Cost',
    )

    operational = fields.Boolean(
        string='Operational',
        default=True,
    )

    notes = fields.Text(
        string='Notes',
    )

    active = fields.Boolean(
        string='Active',
        default=True,
    )
