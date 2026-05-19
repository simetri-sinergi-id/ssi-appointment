# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ResUsers(models.Model):
    _name = "res.users"
    _inherit = [
        "res.users",
    ]

    allowed_appointment_type_ids = fields.Many2many(
        string="Allowed Appointment Type",
        comodel_name="appointment_type",
        relation="rel_appointment_type_2_user",
        column1="user_id",
        column2="type_id",
        help="Appointment types that this user is allowed to handle as an appointee.",
    )
