from odoo import api, fields, models, _


class OkrKeyResult(models.Model):
    _name = 'okr.key_result'
    _description = 'OKR Key Result'

    name = fields.Char('KR', required=True)
    description = fields.Text()
    objective_id = fields.Many2one('okr.objective', ondelete='cascade')
    responsible_id = fields.Many2one('hr.employee', string='Responsible')
    state = fields.Selection([('draft', 'Draft'), ('active', 'Active'), ('cancelled', 'Cancelled'), ('done', 'Done')], default='draft')
    target_value = fields.Float('Target', default=100.0)
    current_value = fields.Float('Current', default=0.0)
    weight = fields.Float('Weight', default=1.0)
    progress = fields.Float('Progress (%)', compute='_compute_progress', store=True)
    task_ids = fields.One2many('project.task', 'kr_id', string='Tasks')

    okr_id = fields.Many2one('okr.okr', related='objective_id.okr_id', string='Related OKR', store=True, readonly=True) # store=true para agrupar

    @api.depends('current_value', 'target_value')
    def _compute_progress(self):
        for kr in self:
            kr.progress = (kr.current_value / kr.target_value * 100) if kr.target_value else 0.0
