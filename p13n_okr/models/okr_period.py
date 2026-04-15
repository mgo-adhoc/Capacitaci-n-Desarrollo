from odoo import fields, models


class OkrPeriod(models.Model):
    _name = 'okr.period'
    _description = 'Periodo OKR'

    name = fields.Char(string='Nombre del Periodo', required=True)
    date_start = fields.Date(string='Fecha de Inicio', required=True)
    date_end = fields.Date(string='Fecha de Fin', required=True)
