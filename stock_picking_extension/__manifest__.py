# -*- coding: utf-8 -*-
{
    'name': 'Stock Picking Extension',
    'version': '16.0.1.0.1',
    'summary': 'Adds a button box to link inventory transfers to their source document (SO/PO).',
    'author': 'DPS-2025',
    'category': 'Inventory/Inventory',
    'depends': [
        'stock',
        'sale_management',
        'purchase',
        'mrp',
    ],
    'data': [
        'views/stock_picking_view.xml',
    ],
    'installable': True,
}