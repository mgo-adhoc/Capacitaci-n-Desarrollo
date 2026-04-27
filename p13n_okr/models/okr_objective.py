from odoo import api, fields, models


class OkrObjective(models.Model):
    _name = 'okr.objective'
    _description = 'Objetivo OKR'

    name = fields.Char(string='Objective', required=True)
    description = fields.Text()
    okr_id = fields.Many2one('okr.okr', string='OKR', ondelete='cascade')
    
    # Para ver quien lleva la tarea
    responsible_id = fields.Many2one('hr.employee', string='Responsible')

    # MAnejo de importancia de objectivos
    type_obj = fields.Selection([('committed', 'Committed'), ('aspirational', 'Aspirational')], string='Type', default='committed')

    # para empezar a implementar en otra stage
    video_url_config = fields.Char(string='Video de Configuración')
    video_url_mid = fields.Char(string='Video de Mitad de Q')
    video_url_end = fields.Char(string='Video de Presentación')

    kr_ids = fields.One2many('okr.key_result', 'objective_id', string='Key Results')
    progress = fields.Float('Total Progress', compute='_compute_progress', store=True)
    task_ids = fields.One2many('project.task', 'objective_id', string='Tasks')
    
    @api.depends('kr_ids.progress', 'kr_ids.weight', 'kr_ids.state')
    def _compute_progress(self):
        for obj in self:
            # Solo contabilizamos los active
            actives = obj.kr_ids.filtered(lambda x: x.state == 'active') # filtro los krs que estan activos
            total_weight = sum(actives.mapped('weight')) # sumamos los pesos
            if actives and total_weight > 0:
                weighted_sum = sum(kr.progress * kr.weight for kr in actives)
                obj.progress = weighted_sum / total_weight
            else:
                obj.progress = 0.0
