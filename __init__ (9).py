from odoo import models, fields


# =========================
# SALE ORDER LINE
# =========================

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    product_types = fields.Selection(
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
# PURCHASE ORDER LINE
# =========================

class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    product_types = fields.Selection(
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

    def _prepare_stock_moves(self, picking):
        """Inject custom fields into stock move (Purchase Flow)"""
        moves = super()._prepare_stock_moves(picking)

        for move_vals in moves:
            move_vals.update({
                'product_type': self.product_types,
                'origin_country_id': self.origin_country_id.id,
                'product_category_type': self.product_category_type,
            })

        return moves


# =========================
# STOCK RULE (SALE FLOW)
# =========================

class StockRule(models.Model):
    _inherit = 'stock.rule'

    def _get_stock_move_values(
        self, product_id, product_qty, product_uom,
        location_id, name, origin, company_id, values
    ):
        move_vals = super()._get_stock_move_values(
            product_id, product_qty, product_uom,
            location_id, name, origin, company_id, values
        )

        sale_line_id = values.get('sale_line_id')
        if sale_line_id:
            sale_line = self.env['sale.order.line'].browse(sale_line_id)

            move_vals.update({
                'product_type': sale_line.product_types,
                'origin_country_id': sale_line.origin_country_id.id,
                'product_category_type': sale_line.product_category_type,
            })

        return move_vals
