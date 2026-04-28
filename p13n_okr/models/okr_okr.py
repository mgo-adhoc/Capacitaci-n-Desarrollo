from datetime import date

from odoo import api, fields, models


class OkrOKR(models.Model):
    _name = 'okr.okr'
    _description = 'OKR'
    # Agrego esto para poder ver lista de arbol
    _parent_name = 'parent_id' # actibolva el ar
    _parent_store = True
    _order = 'parent_path'

    parent_path = fields.Char(index=True, unaccent=False) # para poder ordenar por jerarquia

    name = fields.Char('Title', required=True)
    level = fields.Selection([('organization', 'Organization'),('team', 'Team'),('individual', 'Individual')], required=True, default='team')
    team_id = fields.Many2one('hr.department', string='Team')

    responsible_id = fields.Many2one('hr.employee', string='Responsible')
    parent_id = fields.Many2one('okr.okr', string='Parent OKR')
    child_ids = fields.One2many('okr.okr', 'parent_id', string='Child OKRs')

    cadence = fields.Selection([('annual', 'Annual'), ('quarterly', 'Quarterly')], required=True, default='quarterly')

    year = fields.Integer('Year', default=lambda self: date.today().year, required=True)
    quarter = fields.Selection([('q1', 'Q1'), ('q2', 'Q2'), ('q3', 'Q3'), ('q4', 'Q4')], string='Quarter')
    
    date_start = fields.Date('Start Date', compute='_compute_dates', store=True)
    date_end = fields.Date('End Date', compute='_compute_dates', store=True)

    objective_ids = fields.One2many('okr.objective', 'okr_id', string='Objectives')

    # referencia a un proyecto
    project_id = fields.Many2one('project.project', string='Related Project', readonly=True)

    def action_create_project(self):
        """Crea un proyecto relacionado con este OKR"""
        self.ensure_one()
        if not self.project_id:
            new_project = self.env['project.project'].sudo().create({
                'name': f"Project: {self.name}",
                'user_id': self.responsible_id.user_id.id if self.responsible_id else False,
            })
            self.project_id = new_project.id

        return {
            'type': 'ir.actions.act_window',
            'name': 'Related Project',
            'res_model': 'project.project',
            'view_mode': 'form',
            'res_id': self.project_id.id,
            'target': 'current',
        }

    @api.depends('cadence', 'year', 'quarter')
    def _compute_dates(self):
        for rec in self:
            if rec.cadence == 'annual':
                rec.date_start = date(rec.year, 1, 1)
                rec.date_end = date(rec.year, 12, 31)
            elif rec.cadence == 'quarterly' and rec.quarter:
                quarters = {
                    'q1': ((1, 1), (3, 31)),
                    'q2': ((4, 1), (6, 30)),
                    'q3': ((7, 1), (9, 30)),
                    'q4': ((10, 1), (12, 31)),
                }
                start, end = quarters[rec.quarter]
                rec.date_start = date(rec.year, start[0], start[1])
                rec.date_end = date(rec.year, end[0], end[1])
