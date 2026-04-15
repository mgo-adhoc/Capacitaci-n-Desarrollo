from datetime import date

from odoo import api, fields, models


class OkrOKR(models.Model):
    _name = 'okr.okr'
    _description = 'OKR'

    name = fields.Char('Title', required=True)
    level = fields.Selection([('organization', 'Organization'),('team', 'Team'),('individual', 'Individual')], required=True, default='team')

    responsible_id = fields.Many2one('hr.employee', string='Responsible')
    parent_id = fields.Many2one('okr.okr', string='Parent OKR')
    child_ids = fields.One2many('okr.okr', 'parent_id', string='Child OKRs')

    cadence = fields.Selection([('annual', 'Annual'), ('quarterly', 'Quarterly')], required=True, default='quarterly')

    year = fields.Integer('Year', default=lambda self: date.today().year, required=True)
    quarter = fields.Selection([('q1', 'Q1'), ('q2', 'Q2'), ('q3', 'Q3'), ('q4', 'Q4')], string='Quarter')
    
    date_start = fields.Date('Start Date', compute='_compute_dates', store=True)
    date_end = fields.Date('End Date', compute='_compute_dates', store=True)

    objective_ids = fields.One2many('okr.objective', 'okr_id', string='Objectives')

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
