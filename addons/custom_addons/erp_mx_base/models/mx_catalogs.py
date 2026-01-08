from odoo import fields, models

class ErpMxFiscalRegime(models.Model):
    _name = "erp.mx.fiscal.regime"
    _description = "SAT Fiscal Regime"

    code = fields.Char(required=True, index=True)
    name = fields.Char(required=True)
    active = fields.Boolean(default=True)

class ErpMxCfdiUse(models.Model):
    _name = "erp.mx.cfdi.use"
    _description = "SAT CFDI Use"

    code = fields.Char(required=True, index=True)
    name = fields.Char(required=True)
    active = fields.Boolean(default=True)

    allowed_regime_ids = fields.Many2many(
        "erp.mx.fiscal.regime",
        "erp_mx_cfdi_use_regime_rel",
        "cfdi_use_id",
        "regime_id",
        string="Allowed Fiscal Regimes",
    )
