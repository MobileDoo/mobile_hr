from odoo import models


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    def write(self, vals):
        result = super().write(vals)
        if vals.get('active') is False:
            # Someone who left no longer has the phone of the company: only when no other (active) employee file of
            # the same user is left, e.g. in another company.
            Employee = self.env['hr.employee'].sudo()
            users = self.user_id.filtered(lambda user: not Employee.search_count([('user_id', '=', user.id)]))
            users._mobile_revoke_devices('employee archived')
        return result
