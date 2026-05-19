# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class AppointmentType(models.Model):
    _name = "appointment_type"
    _inherit = [
        "appointment_type",
    ]

    request_date_offset = fields.Integer(
        string="Appointment Request Date Offset",
        default=1,
        help="Number of days from today that the appointment must be scheduled after.",
    )
