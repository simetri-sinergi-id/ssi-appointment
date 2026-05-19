# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class AppointmentTimeSlot(models.Model):
    _name = "appointment_time_slot"
    _inherit = [
        "mixin.master_data",
    ]
    _description = "Appointment Time Slot"
    _order = "sequence, id"

    sequence = fields.Integer(
        string="Sequence",
        default=10,
        help="Determines the display order of this time slot.",
    )
    time_start = fields.Float(
        string="Start",
        required=True,
        help="Start time of this appointment slot (in hours, e.g. 8.5 = 08:30).",
    )
    time_end = fields.Float(
        string="End",
        required=True,
        help="End time of this appointment slot (in hours, e.g. 10.0 = 10:00).",
    )
