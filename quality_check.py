
{
    'name': 'PO Type & Sampling Type Extension',
    'version': '1.0',
    'summary': 'Add PO Type and Sampling Type to Purchase Orders and Receipts',
    'depends': [
        'purchase',
        'stock',
        'quality_control',
    ],
    'data': [
        'views/purchase_order_view.xml',
        'views/stock_picking_view.xml',
        'views/quality_check_views.xml',
    ],
    'installable': True,
    'application': False,
}

