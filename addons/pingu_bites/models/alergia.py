# -*- coding: utf-8 -*-
from odoo import models, fields

class Alergia(models.Model):
    _name = 'pingu.alergia'
    _description = 'Alergia de pingüino'
    _order = 'name'

    name = fields.Char(string='Alergia', required=True)
    descripcion = fields.Text(string='Descripción')
    gravedad = fields.Selection([
        ('1', 'Leve'),
        ('2', 'Moderada'),
        ('3', 'Grave'),
    ], string='Gravedad', required=True, default='1')

    # Relación inversa: qué pingüinos tienen esta alergia
    pinguino_ids = fields.Many2many(
        'pingu.pinguino',
        string='Pingüinos afectados'
    )
