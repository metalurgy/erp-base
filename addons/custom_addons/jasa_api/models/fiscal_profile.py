# -*- coding: utf-8 -*-
from odoo import api, fields, models


class JasaFiscalProfile(models.Model):
    _name = "jasa.fiscal.profile"
    _description = "JaSa Fiscal Profile"
    _order = "create_date desc"

    person_type = fields.Selection(
        [("fisica", "Persona física"), ("moral", "Persona moral")],
        required=True,
    )
    rfc = fields.Char(required=True, index=True)
    zip_code = fields.Char(required=True)

    regime_sat_id = fields.Char(required=True)   # e.g. "605"
    regime_sat_name = fields.Char(required=True) # e.g. "605 - Sueldos ..."
    cfdi_use_id = fields.Char(required=True)     # e.g. "G03"
    cfdi_use_name = fields.Char(required=True)   # e.g. "G03 - Gastos..."

    @api.model
    def create(self, vals):
        # Minimal normalization (optional)
        if vals.get("rfc"):
            vals["rfc"] = vals["rfc"].strip().upper()
        if vals.get("zip_code"):
            vals["zip_code"] = vals["zip_code"].strip()
        return super().create(vals)
