# -*- coding: utf-8 -*-
{
    'name': 'Company Seal',
    'version': '18.0.1.0.0',
    'category': 'Administration',
    'summary': 'Add company seal image to reports',
    'description': """
        Company Seal Management
        =======================
        * Add seal image field to company settings
        * Display seal in report footer (bottom left)
        * Configure seal position and size from document layout
    """,
    'author': 'Your Name',
    'website': 'https://www.yourcompany.com',
    'depends': ['base', 'web', 'account'],
    'data': [
        'views/res_company_views.xml',
        'views/report_templates.xml',
        'views/base_views.xml',
    ],
    'assets': {
        'web.report_assets_common': [
            'company_seal/static/src/scss/company_seal.scss',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
