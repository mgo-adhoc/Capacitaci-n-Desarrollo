from odoo import api, fields, models


class OkrObjective(models.Model):
    _name = 'okr.objective'
    _description = 'Objetivo OKR'

    name = fields.Char(string='Nombre del Objetivo', required=True)
    description = fields.Text(string='Descripción del Objetivo')
    period_id = fields.Many2one('okr.period', string='Periodo', required=True)
    team_id = fields.Many2one('hr.department', string='Departamento')
    
    video_url_config = fields.Char(string='Video de Configuración')
    video_url_mid = fields.Char(string='Video de Mitad de Q')
    video_url_end = fields.Char(string='Video de Presentación')

    kr_ids = fields.One2many('okr.key_result', 'objective_id', string='Resultados Clave')
    progress = fields.Float('Progreso total', compute='_compute_progress', store=True)
    
    @api.depends('kr_ids')
    def _compute_progress(self):
        for obj in self:
            total_weight = sum(obj.kr_ids.mapped('weight'))
            if total_weight > 0:
                weighted_sum = sum(kr.progress * kr.weight for kr in obj.kr_ids)
                obj.progress = weighted_sum / total_weight
            else:
                obj.progress = 0.0
