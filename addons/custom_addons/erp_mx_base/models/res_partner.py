from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    l10n_mx_rfc = fields.Char(string="RFC", help="Mexican Tax ID (RFC)")
    l10n_mx_fiscal_zip = fields.Char(string="Fiscal ZIP", help="ZIP/Postal code used for CFDI")
    l10n_mx_fiscal_regime_id = fields.Many2one(
        "erp.mx.fiscal.regime",
        string="Fiscal Regime",
        ondelete="restrict",
    )

    l10n_mx_cfdi_use_id = fields.Many2one(
        "erp.mx.cfdi.use",
        string="CFDI Use",
        ondelete="restrict",
    )

    @api.onchange("country_id", "is_company")
    def _onchange_mx_defaults(self):
        mx = self.env.ref("base.mx", raise_if_not_found=False)
        if not mx:
            return
        for p in self:
            if p.country_id == mx:
                if not p.l10n_mx_fiscal_regime_id:
                    p.l10n_mx_fiscal_regime_id = self.env.ref(
                        "erp_mx_base.fiscal_regime_601", raise_if_not_found=False
                    )
                if not p.l10n_mx_cfdi_use_id:
                    p.l10n_mx_cfdi_use_id = self.env.ref(
                        "erp_mx_base.cfdi_use_g03", raise_if_not_found=False
                    )