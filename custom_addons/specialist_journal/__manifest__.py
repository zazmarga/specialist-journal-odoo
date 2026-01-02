{
    'name': 'Specialist Journal',
    'version': '1.0',
    'category': 'Extra Tools',
    'depends': [
        'base',
        'contacts',
    ],
    'data': [
        'security/specialist_journal_groups.xml',  # groups
        'security/ir.model.access.csv',  # access to models
        'views/specialist_journal_views.xml',
        'views/res_partner_views.xml', # displayed in the user card
        'wizard/journal_report_wizard_view.xml', # a pop-up window for parameters of report
    ],
    'application': True,
    'installable': True,
}
