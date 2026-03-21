{
    'name': 'Product Extra Flow (Sale + Purchase + Stock)',
    'version': '19.0.1.0.0',
    'summary': 'Adds Product Type, Origin and Category from SO/PO to Stock Moves',
    'author': 'Greytrix Business Soultion',
    'category': 'Sales/Purchase/Inventory',
    'depends': [
        'sale',
        'purchase',
        'stock',
    ],
    'data': [
        'views/sale_purchase_views.xml',
        'views/stock_views.xml',
    ],
    'installable': True,
    'application': False,
}
