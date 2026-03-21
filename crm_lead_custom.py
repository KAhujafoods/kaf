from odoo import models, fields


# =========================
# STOCK MOVE
# =========================

class StockMove(models.Model):
    _inherit = 'stock.move'

    product_type = fields.Selection(
        [('local', 'Local'), ('import', 'Import')],
        string="Product Type"
    )

    origin_country_id = fields.Many2one(
        'res.country',
        string="Origin"
    )

    product_category_type = fields.Selection(
        [
            ('organic', 'Organic'),
            ('conventional', 'Conventional'),
            ('ipm', 'IPM')
        ],
        string="Product Category"
    )


# =========================
# STOCK MOVE LINE
# =========================

class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    product_type = fields.Selection(
        related='move_id.product_type',
        string="Product Type",
        store=True,
        readonly=True
    )

    origin_country_id = fields.Many2one(
        'res.country',
        related='move_id.origin_country_id',
        string="Origin",
        store=True,
        readonly=True
    )

    product_category_type = fields.Selection(
        related='move_id.product_category_type',
        string="Product Category",
        store=True,
        readonly=True
    )
