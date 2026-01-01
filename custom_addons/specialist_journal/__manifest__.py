{
    'name': 'Specialist Journal',
    'version': '1.0',
    'category': 'Extra Tools',
    'depends': ['base'],
    'data': [
        'security/specialist_journal_groups.xml',  # groups
        'security/ir.model.access.csv',  # access to models
        'views/specialist_journal_views.xml',
        'views/res_partner_views.xml', # displayed in the user card
    ],
    'application': True,
    'installable': True,
}
