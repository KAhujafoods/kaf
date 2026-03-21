<odoo>
    <record id="view_quality_check_form_inherit_qty" model="ir.ui.view">
        <field name="name">quality.check.form.inherit.qty</field>
        <field name="model">quality.check</field>
        <field name="inherit_id" ref="quality_control.quality_check_view_form"/>
        <field name="arch" type="xml">
            <xpath expr="//field[@name='product_id']" position="after">
                <field name="product_qty" readonly="1"/>
            </xpath>
        </field>
    </record>
</odoo>
