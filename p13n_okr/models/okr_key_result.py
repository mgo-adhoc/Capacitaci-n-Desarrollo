from odoo import api, fields, models


class OkrKeyResult(models.Model):
    _name = 'okr.key_result'
    _description = 'Resultado Clave'

    name = fields.Char('KR', required=True)
    objective_id = fields.Many2one('okr.objective', ondelete='cascade')
    target_value = fields.Float('Meta', default=100.0)
    current_value = fields.Float('Actual', default=0.0)
    weight = fields.Float('Peso', default=1.0)
    progress = fields.Float('Progreso (%)', compute='_compute_progress', store=True)

    @api.depends('current_value', 'target_value')
    def _compute_progress(self):
        for kr in self:
            kr.progress = (kr.current_value / kr.target_value * 100) if kr.target_value else 0.0
