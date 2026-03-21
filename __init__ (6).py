
<odoo>
    <record id="view_purchase_order_form_inherit_po_type" model="ir.ui.view">
        <field name="name">purchase.order.form.po.type</field>
        <field name="model">purchase.order</field>
        <field name="inherit_id" ref="purchase.purchase_order_form"/>
        <field name="arch" type="xml">
            <xpath expr="//field[@name='partner_id']" position="after">
                <field name="po_type"/>
                <field name="sampling_type"/>
            </xpath>
        </field>
    </record>
</odoo>
