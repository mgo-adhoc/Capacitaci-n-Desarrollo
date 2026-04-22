from odoo import fields, models


class ProjectTask(models.Model):
    _inherit = 'project.task'

    objective_id = fields.Many2one('okr.objective', string='OKR Objective')

    kr_id = fields.Many2one('okr.key_result', string='OKR Key Result', domain="[('objective_id', '=', objective_id)]")
