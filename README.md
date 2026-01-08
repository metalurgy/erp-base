# JaSa ERP – Base Fiscal MX 🇲🇽

**JaSa ERP – Base Fiscal MX** es el módulo base de localización fiscal mexicana para **JaSa ERP**, una solución ERP de **marca propia** construida sobre **Odoo 17**, enfocada en ofrecer una experiencia clara, confiable y vendible para contadores y empresas en México.

Este repositorio representa el **núcleo fiscal inicial** sobre el cual se construyen los flujos de facturación CFDI, contabilidad e inventarios, manteniendo compatibilidad con el SAT y una UI entendible para el usuario final.

---

## 🎯 Objetivo del proyecto

El objetivo inmediato de este módulo es:

- Contar con un **demo funcional y presentable** para contadores
- Mostrar cómo JaSa ERP gestiona **datos fiscales mexicanos reales**
- Servir como **base sólida** para facturación, contabilidad e inventarios
- Mantener independencia de marca sobre Odoo (JaSa ERP ≠ Odoo genérico)

---

## ✅ Estado actual (Demo Ready)

Actualmente el módulo incluye:

### 📚 Catálogos fiscales SAT
- **Regímenes Fiscales**
  - Ej: 601 – General de Ley Personas Morales
  - Ej: 605 – Sueldos y Salarios
- **Usos CFDI**
  - G01 – Adquisición de mercancías
  - G03 – Gastos en general

Cargados desde:
                data/
                ├─ sat_fiscal_regimes.xml
                ├─ sat_cfdi_uses.xml


---

### 👤 Contactos – Pestaña *Mexico (CFDI)*

Se extiende el formulario de **Contactos (res.partner)** con una pestaña dedicada a CFDI:

**Campos disponibles:**
- RFC
- Código Postal Fiscal
- Régimen Fiscal (SAT)
- Uso CFDI (SAT)

📍 Visible únicamente para **empresas**, no contactos individuales.

---

### 🧠 Modelos incluidos

```text
erp.mx.fiscal.regime
erp.mx.cfdi.use

Con campos:

code

name

active

🖥️ Interfaz de usuario (UI)

Menú propio JaSa ERP → México

Catálogos visibles y navegables

Búsqueda, filtros y selección desde formularios

UI limpia, usable y demostrable ante cliente

Arquitectura del módulo

addons/custom_addons/erp_mx_base/
├─ data/
│  ├─ sat_fiscal_regimes.xml
│  ├─ sat_cfdi_uses.xml
│  └─ sat_cfdi_regime_rules.xml
├─ models/
│  ├─ mx_catalogs.py
│  ├─ res_partner.py
│  └─ account_move.py
├─ views/
│  ├─ mx_catalogs_views.xml
│  ├─ mx_menus.xml
│  └─ res_partner_views.xml
├─ security/
│  └─ ir.model.access.csv
├─ __manifest__.py
└─ __init__.py

Instalación (entorno Docker)
docker compose exec odoo odoo -d beta1 -u erp_mx_base --stop-after-init
docker compose restart odoo

Validación rápida (Odoo Shell)
env["erp.mx.fiscal.regime"].search([]).mapped("code")
env["erp.mx.cfdi.use"].search([]).mapped("code")


Resultado esperado:

['601', '605']
['G01', 'G03']