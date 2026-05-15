# -*- coding: utf-8 -*-
{
    'name': "Pingu Bites",
    'summary': "Gestión de croquetas para pingüinos y control de alergias",
    'description': """
        Módulo de gestión para la empresa Pingu Bites, especializada en
        la fabricación y venta de croquetas para pingüinos.
        Permite gestionar el catálogo de croquetas, el registro de pingüinos
        clientes, sus alergias y los pedidos realizados.
    """,
    'author': "Pingu Bites S.L.",
    'website': "https://www.pingubites.com",
    'category': 'Sales',
    'version': '17.0.1.0.0',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequences.xml', 
        'views/alergia_views.xml',
        'views/croqueta_views.xml',
        'views/pinguino_views.xml',
        'views/pedido_views.xml',
        'views/res_partner_views.xml',
        'report/pinguino_report.xml',
        'views/menu.xml',

    ],
    'demo': [
        'data/demo_data.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'pingu_bites/static/src/css/styles.css',
        ],
    },
    'application': True,
    'installable': True,
}
