from odoo import api, fields, models


class ProjectTask(models.Model):
    _inherit = 'project.task'

    objective_id = fields.Many2one('okr.objective', string='OKR Objective')

    kr_id = fields.Many2one('okr.key_result', string='OKR Key Result')

    @api.onchange('kr_id')
    def _onchange_kr_id(self):
        for rec in self:
            rec.objective_id = rec.kr_id.objective_id or False
            # Autocompletar project desde okr.objective.kr si es que tiene
            okr_project = False
            if rec.kr_id and rec.kr_id.objective_id and rec.kr_id.objective_id.okr_id:
                okr_project = rec.kr_id.objective_id.okr_id.project_id
            rec.project_id = okr_project and okr_project.id or False

    @api.onchange('objective_id')
    def _onchange_objective_id(self):
        for rec in self:
            # Autocompletar project
            okr_project = False
            if rec.objective_id and rec.objective_id.okr_id:
                okr_project = rec.objective_id.okr_id.project_id
            rec.project_id = okr_project and okr_project.id or False
