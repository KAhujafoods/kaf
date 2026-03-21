
<odoo>
    <record id="view_stock_picking_form_inherit_po_type" model="ir.ui.view">
        <field name="name">stock.picking.form.po.type</field>
        <field name="model">stock.picking</field>
        <field name="inherit_id" ref="stock.view_picking_form"/>
        <field name="arch" type="xml">
            <xpath expr="//field[@name='origin']" position="after">
                <field name="po_type"/>
                <field name="sampling_type"/>
            </xpath>
        </field>
    </record>
</odoo>

