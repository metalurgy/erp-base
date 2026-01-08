{
    "name": "ERP MX Base",
    "version": "17.0.1.0.0",
    "category": "Accounting",
    "summary": "Base module for Mexican ERP customizations",
    "author": "JaSa ERP",
    "license": "LGPL-3",
    "depends": ["account", "sale", "purchase", "stock"],
    "data": [
              "security/ir.model.access.csv",
              "views/mx_catalogs_views.xml",
              "views/mx_menus.xml",
              "data/sat_fiscal_regimes.xml",
              "data/sat_cfdi_uses.xml",
              "data/sat_cfdi_regime_rules.xml",
              "views/res_partner_views.xml",
              ],
    "installable": True,
    "application": False
}
