# -*- coding: utf-8 -*-
from __future__ import annotations

import re
from odoo import http
from odoo.http import request

DEMO_REGIMES = {
    "moral": [
        {"id": "601", "name": "601 - General de Ley Personas Morales"},
    ],
    "fisica": [
        {"id": "605", "name": "605 - Sueldos y Salarios e Ingresos Asimilados a Salarios"},
        {"id": "626", "name": "626 - Régimen Simplificado de Confianza"},
    ],
}

DEMO_CFDI_USES = [
    {"id": "G03", "name": "G03 - Gastos en general"},
    {"id": "S01", "name": "S01 - Sin efectos fiscales"},
    {"id": "P01", "name": "P01 - Por definir"},
]


def _norm_person_type(v: str) -> str:
    if not v:
        return ""
    s = v.strip().lower()
    s = s.replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")
    s = re.sub(r"\s+", " ", s)
    if s in ("fisica", "persona fisica", "pf", "physical", "individual"):
        return "fisica"
    if s in ("moral", "persona moral", "pm", "company", "corporate"):
        return "moral"
    return s


def validate_regime_cfdi(regime_id: str, cfdi_use_id: str):
    if regime_id == "626" and cfdi_use_id == "G03":
        return False, "Combinación inválida: RESICO (626) no puede usar Uso CFDI G03."
    return True, ""


def _pick(d: dict, *keys: str, default=None):
    for k in keys:
        if k in d and d.get(k) not in (None, ""):
            return d.get(k)
    return default


def _find_name(items, item_id: str) -> str:
    for it in items:
        if it.get("id") == item_id:
            return it.get("name") or ""
    return ""


class JaSaApiController(http.Controller):
    # nginx: /api/... -> proxy_pass http://odoo:8069/  (strip /api)
    # so Odoo routes must be WITHOUT /api prefix.

    @http.route("/jasa/api/ping", type="json", auth="public", methods=["POST"], csrf=False)
    def ping(self, **params):
        return {"ok": True, "product": "JaSa ERP", "api": "jasa_api"}

    @http.route("/jasa/api/regimes", type="json", auth="public", methods=["POST"], csrf=False)
    def regimes(self, **params):
        person_type = _norm_person_type(_pick(params, "person_type", "tipo_persona", default=""))
        items = DEMO_REGIMES.get(person_type, [])
        return {"ok": True, "items": items, "person_type": person_type}

    @http.route("/jasa/api/cfdi_uses", type="json", auth="public", methods=["POST"], csrf=False)
    def cfdi_uses(self, **params):
        return {"ok": True, "items": DEMO_CFDI_USES}

    @http.route("/jasa/api/validate_fiscal", type="json", auth="public", methods=["POST"], csrf=False)
    def validate_fiscal(self, **params):
        regime_id = (_pick(params, "regime_id", "regime", "regimen", default="") or "").strip()
        cfdi_use_id = (_pick(params, "cfdi_use_id", "cfdi_use", "uso_cfdi", default="") or "").strip()
        ok, message = validate_regime_cfdi(regime_id, cfdi_use_id)
        return {"ok": ok, "message": message}

    @http.route("/jasa/api/save_fiscal_profile", type="json", auth="public", methods=["POST"], csrf=False)
    def save_fiscal_profile(self, **params):
        # Public API contract: person_type, rfc, zip_code, regime_id, cfdi_use_id
        person_type = _norm_person_type(_pick(params, "person_type", "tipo_persona", default=""))

        rfc = (_pick(params, "rfc", "vat", default="") or "").strip().upper()
        # Standardize on zip_code (accept zip for backward compatibility)
        zip_code = (_pick(params, "zip_code", "postal_code", "cp", "zip", default="") or "").strip()

        # Public API uses regime_id, internally stored as regime_sat_id
        regime_id = (_pick(params, "regime_id", "regime", "regimen", default="") or "").strip()
        cfdi_use_id = (_pick(params, "cfdi_use_id", "cfdi_use", "uso_cfdi", default="") or "").strip()

        missing = []
        if not person_type:
            missing.append("person_type")
        if not rfc:
            missing.append("rfc")
        if not zip_code:
            missing.append("zip_code")
        if not regime_id:
            missing.append("regime_id")
        if not cfdi_use_id:
            missing.append("cfdi_use_id")

        if missing:
            return {"ok": False, "missing": missing}

        ok, message = validate_regime_cfdi(regime_id, cfdi_use_id)
        if not ok:
            return {"ok": False, "message": message}

        regime_name = _find_name(DEMO_REGIMES.get(person_type, []), regime_id) or regime_id
        cfdi_use_name = _find_name(DEMO_CFDI_USES, cfdi_use_id) or cfdi_use_id

        # Map public regime_id to internal regime_sat_id
        vals = {
            "person_type": person_type,
            "rfc": rfc,
            "zip_code": zip_code,
            "regime_sat_id": regime_id,  # Intentional: regime_id → regime_sat_id
            "regime_sat_name": regime_name,
            "cfdi_use_id": cfdi_use_id,
            "cfdi_use_name": cfdi_use_name,
        }

        rec = request.env["jasa.fiscal.profile"].sudo().create(vals)
        return {"ok": True, "profile_id": rec.id}
