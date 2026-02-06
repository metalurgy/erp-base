{
    "name": "JaSa ERP - Branding",
    "version": "1.0.0",
    "summary": "White-label branding for JaSa ERP (Community)",
    "category": "Hidden",
    "license": "LGPL-3",
    "depends": ["web"],
    "assets": {
        "web.assets_backend": [
            "jasa_branding/static/src/js/title.js",
        ],
    },
    "data": [
        "views/branding.xml",
        "views/webclient_title.xml",
    ],
    "application": False,
    "installable": True,
}
