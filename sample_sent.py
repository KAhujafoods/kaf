<odoo>

    <!-- SALE ORDER -->
    <record id="view_sale_order_form_inherit_product_extra" model="ir.ui.view">
        <field name="name">sale.order.form.product.extra</field>
        <field name="model">sale.order</field>
        <field name="inherit_id" ref="sale.view_order_form"/>
        <field name="arch" type="xml">
            <xpath expr="//field[@name='order_line']/list/field[@name='product_template_id']" position="after">
                <field name="product_types"/>
                <field name="origin_country_id"
                       attrs="{'invisible': [('product_types', '!=', 'import')]}"/>
                <field name="product_category_type"/>
            </xpath>
        </field>
    </record>

    <!-- PURCHASE ORDER -->
    <record id="view_purchase_order_form_inherit_product_extra" model="ir.ui.view">
        <field name="name">purchase.order.form.product.extra</field>
        <field name="model">purchase.order</field>
        <field name="inherit_id" ref="purchase.purchase_order_form"/>
        <field name="arch" type="xml">
            <xpath expr="//field[@name='order_line']/list/field[@name='product_id']" position="after">
                <field name="product_types"/>
                <field name="origin_country_id"
                       attrs="{'invisible': [('product_types', '!=', 'import')]}"/>
                <field name="product_category_type"/>
            </xpath>
        </field>
    </record>

</odoo>
