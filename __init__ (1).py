<?xml version="1.0" encoding="UTF-8"?>
<odoo>

    <!-- ===================== PURCHASE ORDER LOCAL (EXPORT FORMAT) ===================== -->
    <template id="purchase_order_report_template_export">
        <t t-name="custom_reports.purchase_order_report_template_export">
            <!-- <t t-call="web.external_layout"> -->
                <main>
                    <meta charset="UTF-8"/>
                    <style>
                        table {
                            width: 100%;
                            border-collapse: collapse;
                            table-layout: fixed;
                        }
                        thead {
                            display: table-header-group;
                        }
                        tr {
                            page-break-inside: avoid;
                        }
                        th, td {
                            border: 1px solid #000;
                            padding: 4px 6px;
                            font-size: 11px;
                            line-height: 1.2;
                            vertical-align: top;
                            word-wrap: break-word;
                        }
                        table.no-border,
                        table.no-border tr,
                        table.no-border td {
                            border: none !important;
                        }
                        .text-center { text-align: center; }
                        .text-right { text-align: right; }
                    </style>

                    <t t-foreach="docs" t-as="doc">
                        <div class="page" style="font-family:Arial; padding:10px;">
                            <table class="no-border" style="width:100%;">
                                <tr>
                                    <td style="width:25%; vertical-align:top;">
                                        <img t-if="doc.company_id.logo"
                                             t-att-src="image_data_uri(doc.company_id.logo)"
                                             style="max-height:60px; max-width:100%;"/>
                                    </td>

                                    <td style="width:75%; vertical-align:top;">
                                        <strong t-esc="doc.company_id.name"/><br/>
                                        <t t-esc="doc.company_id.street"/><br/>
                                        <t t-esc="doc.company_id.city"/> -
                                        <t t-esc="doc.company_id.zip"/>,
                                        <t t-esc="doc.company_id.country_id.name"/><br/>
                                        Phone: <t t-esc="doc.company_id.phone"/><br/>
                                        GSTIN: <t t-esc="doc.company_id.vat"/>
                                    </td>
                                </tr>
                            </table>

                            <hr style="margin:6px 0;"/>

                            <!-- ===================== HEADER ===================== -->
                            <div style="text-align:center; padding-bottom:6px;">
                                <h4 style="margin:0;">Purchase Order Import</h4>
                            </div>

                            <!-- ===================== PO META ===================== -->
                            <table class="no-border">
                                <tr>
                                    <td style="width:70%;"></td>
                                    <td style="width:30%; text-align:right;">
                                        <strong>PO Ref. No.:</strong> <t t-esc="doc.name"/><br/>
                                        <strong>PO Date:</strong>
                                        <t t-esc="doc.date_order.strftime('%d/%m/%Y')"/>
                                    </td>
                                </tr>
                            </table>

                            <br/>

                            <!-- ===================== VENDOR & SHIPPING ===================== -->
                            <table class="no-border" style="width:100%; border:0; border-collapse:collapse;">
    <tr>
        <!-- ================= VENDOR DETAILS ================= -->
        <td style="width:50%; vertical-align:top;">
            <strong>Vendor Details</strong><br/>
            <t t-esc="doc.partner_id.name"/><br/>
            <t t-esc="doc.partner_id.street"/><br/>
            <t t-esc="doc.partner_id.city"/>,
            <t t-esc="doc.partner_id.country_id.name"/><br/>
            Contact No.: <t t-esc="doc.partner_id.phone"/><br/>
            GSTIN: <t t-esc="doc.partner_id.vat"/>
        </td>

        <!-- ================= SHIPPING + BROKER DETAILS ================= -->
        <td style="width:50%; vertical-align:top;">
            <strong>Shipping Address</strong><br/>

            <t t-if="doc.dest_address_id">
                <t t-esc="doc.dest_address_id.name"/><br/>
                <t t-esc="doc.dest_address_id.street"/><br/>
                <t t-esc="doc.dest_address_id.city"/>,
                <t t-esc="doc.dest_address_id.country_id.name"/>
            </t>
            <t t-else="">
                <t t-esc="doc.company_id.name"/><br/>
                <t t-esc="doc.company_id.street"/><br/>
                <t t-esc="doc.company_id.city"/>,
                <t t-esc="doc.company_id.country_id.name"/>
            </t>
            <br/>

            <div style="height:12px;"></div>

            <!-- ===== BROKER DETAILS (UNDER SHIPPING ADDRESS) ===== -->
            <div style="margin-top:8px;">
                <strong>Broker Details</strong><br/>

                <t t-if="doc.x_studio_vendor_name or doc.x_studio_broker_no">
                    Broker Name:
                    <t t-esc="doc.x_studio_vendor_name or ''"/><br/>

                    Broker No:
                    <t t-esc="doc.x_studio_broker_no or ''"/>
                </t>
            </div>
        </td>
    </tr>
</table>

<br/>


                            <!-- ===================== PRODUCT TABLE (EXPORT FORMAT) ===================== -->
    <table style="width:100%; border:0; border-collapse:collapse;">
        <thead>
            <tr>
                <th style="border:1px solid #000;width:35px;">Sr. No.</th>
                <th style="border:1px solid #000;">Product Name</th>
                <th style="border:1px solid #000;width:150px;">Quantity</th>
                <th style="border:1px solid #000;width:150px;">Unit Price</th>
                <!-- <th style="border:1px solid #000;">Taxes</th> -->
                <th style="border:1px solid #000;width:150px;">Total Amount</th>
            </tr>
        </thead>
        <tbody>

            <t t-set="sr" t-value="0"/>

            <t t-foreach="doc.order_line" t-as="line">

                <!-- ===== NORMAL PRODUCT LINE ===== -->
                <t t-if="not line.display_type">
                    <t t-set="sr" t-value="sr + 1"/>
                    <tr>
                        <td style="border:1px solid #000; text-align:center;">
                            <t t-esc="sr"/>
                        </td>

                        <td style="border:1px solid #000; text-align:center;">
                            <span style="white-space:pre-line;">
                                <t t-esc="line.name"/>
                            </span>
                        </td>

                        <td style="border:1px solid #000; text-align:center;">
                            <t t-esc="line.product_qty"/>
                            <t t-esc="line.product_uom_id.name"/>
                        </td>

                        <td style="border:1px solid #000; text-align:center;">
                             <t t-esc="line.price_unit"/>
                        </td>

                        <!-- <td style="border:1px solid #000; text-align:center;">
    <t t-esc="line.tax_ids.mapped('name')"/>
</td> -->

                        <td style="border:1px solid #000; text-align:center;">
                             <t t-esc="line.price_subtotal"
                                 t-options="{'widget': 'monetary', 'display_currency': doc.currency_id}"/>
                        </td>
                    </tr>
                </t>

                <!-- ===== SECTION LINE ===== -->
                <t t-if="line.display_type == 'line_section'">
                    <tr>
                        <td colspan="5"
                            style="border:1px solid #000;
                                   font-weight:bold;
                                   background:#f2f2f2;
                                   padding:6px;">
                            <span style="white-space:pre-line;">
                                <t t-esc="line.name"/>
                            </span>
                        </td>
                    </tr>
                </t>

                <!-- ===== NOTE LINE ===== -->
                <t t-if="line.display_type == 'line_note'">
                    <tr>
                        <td colspan="5"
                            style="border:1px solid #000;
                                   font-style:italic;
                                   padding:6px;">
                            <span style="white-space:pre-line;">
                                <t t-esc="line.name"/>
                            </span>
                        </td>
                    </tr>
                </t>

            </t>

        </tbody>
    </table>
<br/>


                            <!-- ===================== TOTALS ===================== -->
                            <table class="no-border" style="width:40%; float:right;">
    <!-- Sub Total -->
    <tr>
        <td class="text-center">Sub Total:</td>
        <td class="text-center"><t t-esc="doc.amount_untaxed"
                                    t-options="{'widget': 'monetary', 'display_currency': doc.currency_id}"/></td>
    </tr>

    <!-- TAX PERCENTAGES -->
    <t t-set="tax_list" t-value="[]"/>
    <t t-foreach="doc.order_line" t-as="line">
        <t t-foreach="line.tax_ids" t-as="tax">
            <t t-if="tax.amount not in tax_list">
                <t t-set="tax_list" t-value="tax_list + [tax.amount]"/>
            </t>
        </t>
    </t>

    <t t-foreach="tax_list" t-as="tax">
        <tr>
            <td class="text-center">Tax:</td>
            <td class="text-center"><t t-esc="tax"/>%</td>
        </tr>
    </t>

    <!-- Discount -->
    <tr>
        <td class="text-center">Discount:</td>
        <td class="text-center"> 0.00</td>
    </tr>

    <!-- Grand Total -->
    <tr>
        <td class="text-center"><strong>Grand Total:</strong></td>
        <td class="text-center">
            <strong><t t-esc="doc.amount_total"
                        t-options="{'widget': 'monetary', 'display_currency': doc.currency_id}"/></strong>
        </td>
    </tr>
</table>


                            <div style="clear:both;"></div>

                            <br/>

                            <!-- ===================== FOOTER ===================== -->
                            <strong>Amount In Words:</strong>
                            <t t-esc="doc.currency_id.amount_to_text(doc.amount_total)"/><br/>

                            <strong>Freight Terms:</strong><t t-esc="doc.incoterm_id.name"/><br/>

                            <strong>Payment Terms:</strong>
                            <t t-esc="doc.payment_term_id.name"/><br/><br/>

                            <strong>Remarks:</strong>
                            <span style="white-space:pre-line;">
                                <t t-esc="doc.x_studio_remarks"/>
                            </span>

                            <br/><br/>

                            <!-- ===================== DISCLAIMER ===================== -->
<strong>Disclaimer:</strong><br/>
<!-- <span style="font-size:14px; line-height:1.5; font-weight:bold"> -->
    Once the material has been dispatched from our premises, we shall not be held responsible for any concerns,
    damages, or issues arising thereafter during transit, handling, or storage.<br/>Furthermore, any test results 
    or quality reports submitted by us prior to dispatch shall be considered final and binding.<br/>No claims,objections, 
    or disputes regarding the quality, specifications, or test parameters shall be entertained after dispatch.
<!-- </span> -->

<br/><br/>

                            <!-- ===================== SIGNATURE ===================== -->
                            <table class="no-border" style="width:100%; border:0; border-collapse:collapse; margin-top:30px;">
    <tr>
        <td style="width:50%; vertical-align:top;">
            <strong><t t-esc="doc.partner_id.name"/></strong><br/>
            (Seller's Confirmation)<br/><br/><br/><br/>
            (Authorised Signatory)
        </td>

        <td style="width:50%; text-align:right; vertical-align:top;">
            <strong><t t-esc="doc.company_id.name"/></strong><br/>
            (Buyer's Confirmation)<br/><br/><br/><br/>
            (Authorised Signatory)
        </td>
    </tr>
</table>

                        </div>
                    </t>

                </main>
            <!-- </t> -->
        </t>
    </template>

    <!-- ===================== REPORT ACTION ===================== -->
    <record id="action_purchase_order_local_export_style_export" model="ir.actions.report">
        <field name="name">Purchase Order Import</field>
        <field name="model">purchase.order</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">custom_reports.purchase_order_report_template_export</field>
        <field name="report_file">custom_reports.purchase_order_report_template_export</field>
        <field name="binding_model_id" ref="purchase.model_purchase_order"/>
        <field name="binding_type">report</field>
    </record>

</odoo>
