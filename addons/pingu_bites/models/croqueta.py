# -*- coding: utf-8 -*-
from odoo import models, fields, api

class Croqueta(models.Model):
    _name = 'pingu.croqueta'
    _description = 'Croqueta para pingüinos'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    descripcion = fields.Text(string='Descripción')
    peso_gr = fields.Integer(string='Peso (gr)', required=True)
    sabor = fields.Selection([
        ('pescado', 'Pescado'),
        ('calamar', 'Calamar'),
        ('krill', 'Krill'),
        ('mixto', 'Mixto'),
    ], string='Sabor principal', required=True, default='pescado')
    activa = fields.Boolean(string='Disponible', default=True)

    # Precio base por gramo según sabor (€/gr)
    precio_por_gr = fields.Float(
        string='Precio base (€/gr)',
        compute='_compute_precio_por_gr',
        store=True
    )
    precio = fields.Float(
        string='Precio (€)',
        compute='_compute_precio',
        store=True
    )

    # Alérgenos
    alergia_ids = fields.Many2many('pingu.alergia', string='Contiene alérgenos')
    num_alergenos = fields.Integer(
        string='Nº alérgenos',
        compute='_compute_num_alergenos',
        store=True
    )

    # Precio por gramo según sabor
    @api.depends('sabor')
    def _compute_precio_por_gr(self):
        tarifas = {
            'pescado': 0.008,   # 8€/kg
            'calamar': 0.010,   # 10€/kg
            'krill':   0.014,   # 14€/kg
            'mixto':   0.009,   # 9€/kg
        }
        for rec in self:
            rec.precio_por_gr = tarifas.get(rec.sabor, 0.008)

    # Precio final = precio_por_gr x peso_gr
    @api.depends('precio_por_gr', 'peso_gr')
    def _compute_precio(self):
        for rec in self:
            rec.precio = round(rec.precio_por_gr * rec.peso_gr, 2)

    @api.depends('alergia_ids')
    def _compute_num_alergenos(self):
        for rec in self:
            rec.num_alergenos = len(rec.alergia_ids)
