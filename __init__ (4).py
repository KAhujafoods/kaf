from odoo import models, fields, api


# ---------------------------------------------------------
# Stock Picking
# ---------------------------------------------------------
class StockPicking(models.Model):
    _inherit = 'stock.picking'

    po_type = fields.Selection(
        [
            ('regular', 'Regular PO'),
            ('sample', 'Vendor Sample'),
        ],
        string='PO Type',
    )

    sampling_type = fields.Selection(
        [
            ('internal', 'Internal Specification'),
            ('supplier', 'Supplier Specification'),
            ('sample', 'Sample Specification'),
        ],
        string='Sampling Type',
    )


# ---------------------------------------------------------
# Stock Move (ODOO 19 COMPATIBLE)
# ---------------------------------------------------------
class StockMove(models.Model):
    _inherit = 'stock.move'

    @api.model_create_multi
    def create(self, vals_list):
        moves = super().create(vals_list)

        PurchaseOrder = self.env['purchase.order']

        for move in moves:
            picking = move.picking_id

            if not picking:
                continue

            # Do NOT overwrite manually entered values
            if picking.po_type or picking.sampling_type:
                continue

            # Only incoming receipts
            if picking.picking_type_id.code != 'incoming':
                continue

            # Get PO using origin (Odoo 19 way)
            po = False
            if picking.origin:
                po = PurchaseOrder.search(
                    [('name', '=', picking.origin)],
                    limit=1
                )

            if po:
                picking.write({
                    'po_type': po.po_type,
                    'sampling_type': po.sampling_type,
                })

        return moves
