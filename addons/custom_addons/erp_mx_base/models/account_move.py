from odoo import api, fields, models

class AccountMove(models.Model):
    _inherit = "account.move"

    l10n_mx_rfc = fields.Char(string="RFC")
    l10n_mx_fiscal_regime_id = fields.Many2one("erp.mx.fiscal.regime", string="Fiscal Regime")
    l10n_mx_cfdi_use_id = fields.Many2one("erp.mx.cfdi.use", string="CFDI Use")

    @api.onchange("partner_id")
    def _onchange_partner_mx_cfdi(self):
        for m in self:
            p = m.partner_id
            if not p:
                continue
            m.l10n_mx_rfc = p.l10n_mx_rfc
            m.l10n_mx_fiscal_regime_id = p.l10n_mx_fiscal_regime_id
            m.l10n_mx_cfdi_use_id = p.l10n_mx_cfdi_use_id

    @api.model_create_multi
    def create(self, vals_list):
        moves = super().create(vals_list)
        for m in moves:
            p = m.partner_id
            if p and not m.l10n_mx_rfc:
                m.l10n_mx_rfc = p.l10n_mx_rfc
                m.l10n_mx_fiscal_regime_id = p.l10n_mx_fiscal_regime_id
                m.l10n_mx_cfdi_use_id = p.l10n_mx_cfdi_use_id
        return moves
