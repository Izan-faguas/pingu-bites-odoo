# -*- coding: utf-8 -*-
from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'

    pinguino_ids = fields.One2many(
        'pingu.pinguino',
        'cuidador_id',
        string='Pingüinos a cargo'
    )
    num_pinguinos = fields.Integer(
        string='Nº pingüinos',
        compute='_compute_num_pinguinos',
    )
    es_cuidador = fields.Boolean(
        string='Es cuidador',
        compute='_compute_es_cuidador',
    )

    @api.depends('pinguino_ids')
    def _compute_num_pinguinos(self):
        for rec in self:
            rec.num_pinguinos = len(rec.pinguino_ids)

    @api.depends('num_pinguinos')
    def _compute_es_cuidador(self):
        for rec in self:
            rec.es_cuidador = rec.num_pinguinos > 0