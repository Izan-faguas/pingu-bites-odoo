# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class Pinguino(models.Model):
    _name = 'pingu.pinguino'
    _description = 'Pingüino cliente'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    especie = fields.Selection([
        ('emperador', 'Pingüino Emperador'),
        ('africano', 'Pingüino Africano'),
        ('azul', 'Pingüino Azul'),
        ('macaroni', 'Pingüino Macaroni'),
        ('otro', 'Otro'),
    ], string='Especie', required=True, default='emperador')
    edad = fields.Integer(string='Edad (años)')
    peso_kg = fields.Float(string='Peso (kg)')
    activo = fields.Boolean(string='Activo', default=True)

    # Cuidador
    cuidador_id = fields.Many2one(
        'res.partner',
        string='Cuidador',
        help='Contacto responsable de este pingüino'
    )
    cuidador_email = fields.Char(
        string='Email del cuidador',
        related='cuidador_id.email',
        readonly=True
    )
    cuidador_telefono = fields.Char(
        string='Teléfono del cuidador',
        related='cuidador_id.phone',
        readonly=True
    )

    # Alergias
    alergia_ids = fields.Many2many('pingu.alergia', string='Alergias')

    # Pedidos
    pedido_ids = fields.One2many('pingu.pedido', 'pinguino_id', string='Pedidos')

    # ── Campos calculados con @api.depends ──

    num_pedidos = fields.Integer(
        string='Nº pedidos',
        compute='_compute_num_pedidos',
        store=True
    )
    alto_consumo = fields.Boolean(
        string='Alto consumo',
        compute='_compute_alto_consumo',
        store=True,
        help='Se marca automáticamente si el pingüino tiene más de 5 pedidos'
    )
    gasto_total = fields.Float(
        string='Gasto total (€)',
        compute='_compute_gasto_total',
        store=True,
        help='Suma de todos los pedidos entregados'
    )
    croquetas_aptas = fields.Many2many(
        'pingu.croqueta',
        string='Croquetas aptas',
        compute='_compute_croquetas_aptas'
    )
    num_alergias = fields.Integer(
        string='Nº alergias',
        compute='_compute_num_alergias',
        store=True
    )

    @api.depends('pedido_ids')
    def _compute_num_pedidos(self):
        for rec in self:
            rec.num_pedidos = len(rec.pedido_ids)

    @api.depends('num_pedidos')
    def _compute_alto_consumo(self):
        for rec in self:
            rec.alto_consumo = rec.num_pedidos > 5

    @api.depends('pedido_ids', 'pedido_ids.total', 'pedido_ids.estado')
    def _compute_gasto_total(self):
        for rec in self:
            pedidos_entregados = rec.pedido_ids.filtered(
                lambda p: p.estado == 'entregado'
            )
            rec.gasto_total = sum(pedidos_entregados.mapped('total'))

    @api.depends('alergia_ids')
    def _compute_croquetas_aptas(self):
        todas = self.env['pingu.croqueta'].search([('activa', '=', True)])
        for rec in self:
            aptas = todas.filtered(
                lambda c: not (c.alergia_ids & rec.alergia_ids)
            )
            rec.croquetas_aptas = aptas

    @api.depends('alergia_ids')
    def _compute_num_alergias(self):
        for rec in self:
            rec.num_alergias = len(rec.alergia_ids)

    # ── Validaciones con @api.constrains ──

    @api.constrains('edad')
    def _check_edad(self):
        for rec in self:
            if rec.edad < 0 or rec.edad > 50:
                raise ValidationError('La edad debe estar entre 0 y 50 años.')

    @api.constrains('peso_kg')
    def _check_peso(self):
        for rec in self:
            if rec.peso_kg < 0:
                raise ValidationError('El peso no puede ser negativo.')

    @api.constrains('cuidador_id')
    def _check_carga_cuidador(self):
        for rec in self:
            if rec.cuidador_id:
                total = self.search_count([
                    ('cuidador_id', '=', rec.cuidador_id.id),
                    ('id', '!=', rec.id)
                ])
                if total >= 10:
                    raise ValidationError(
                        f'El cuidador {rec.cuidador_id.name} ya tiene '
                        f'{total} pingüinos asignados. Máximo 10.'
                    )