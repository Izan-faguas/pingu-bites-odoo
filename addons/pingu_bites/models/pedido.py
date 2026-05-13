# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Pedido(models.Model):
    _name = 'pingu.pedido'
    _description = 'Pedido de croquetas'
    _order = 'fecha desc'

    name = fields.Char(
        string='Referencia',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: self.env['ir.sequence'].next_by_code('pingu.pedido') or 'Nuevo'
    )
    pinguino_id = fields.Many2one('pingu.pinguino', string='Pingüino',
                                  required=True, ondelete='cascade')
    croqueta_id = fields.Many2one('pingu.croqueta', string='Croqueta',
                                  required=True)
    cantidad = fields.Integer(string='Cantidad (kg)', required=True, default=1)
    fecha = fields.Date(string='Fecha', default=fields.Date.today)
    estado = fields.Selection([
        ('borrador', 'Borrador'),
        ('confirmado', 'Confirmado'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
    ], string='Estado', default='borrador', required=True)

    total = fields.Float(string='Total (€)', compute='_compute_total', store=True)
    apto = fields.Boolean(string='Apto para el pingüino',
                          compute='_compute_apto', store=True)
    aviso_alergia = fields.Char(
        string='Aviso',
        compute='_compute_apto',
        store=True
    )

    # ── @api.depends ──

    @api.depends('croqueta_id', 'cantidad')
    def _compute_total(self):
        for rec in self:
            if rec.croqueta_id:
                rec.total = rec.croqueta_id.precio * rec.cantidad
            else:
                rec.total = 0.0

    @api.depends('croqueta_id', 'pinguino_id')
    def _compute_apto(self):
        for rec in self:
            if rec.croqueta_id and rec.pinguino_id:
                alergias_pingu = rec.pinguino_id.alergia_ids
                alergias_croqueta = rec.croqueta_id.alergia_ids
                conflicto = alergias_pingu & alergias_croqueta
                if conflicto:
                    rec.apto = False
                    nombres = ', '.join(conflicto.mapped('name'))
                    rec.aviso_alergia = f'Alérgeno detectado: {nombres}'
                else:
                    rec.apto = True
                    rec.aviso_alergia = '✓ Sin conflictos alérgicos'
            else:
                rec.apto = True
                rec.aviso_alergia = ''

    # ── @api.onchange — aviso inmediato en el formulario ──

    @api.onchange('croqueta_id', 'pinguino_id')
    def _onchange_verificar_alergia(self):
        if self.croqueta_id and self.pinguino_id:
            alergias_pingu = self.pinguino_id.alergia_ids
            alergias_croqueta = self.croqueta_id.alergia_ids
            conflicto = alergias_pingu & alergias_croqueta
            if conflicto:
                nombres = ', '.join(conflicto.mapped('name'))
                return {
                    'warning': {
                        'title': '⚠️ Alergia detectada',
                        'message': (
                            f'{self.pinguino_id.name} es alérgico/a a: {nombres}.\n'
                            f'Esta croqueta contiene ese alérgeno.'
                        )
                    }
                }

    # ── Validaciones ──

    @api.constrains('cantidad')
    def _check_cantidad(self):
        for rec in self:
            if rec.cantidad <= 0:
                raise ValidationError('La cantidad debe ser mayor que 0.')

    # ── Acciones de botones ──

    def action_confirmar(self):
        self.write({'estado': 'confirmado'})

    def action_entregar(self):
        self.write({'estado': 'entregado'})

    def action_cancelar(self):
        self.write({'estado': 'cancelado'})