{
    'name': 'Hospital Maintenance Management System',
    'version': '19.0.1.0.0',
    'summary': 'Preventive and Corrective Hospital Maintenance',
    'category': 'Operations/Maintenance',
    'author': 'Ahmad Zakir',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'mail',
        'hr',
        'product',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/maintenance_equipment_views.xml',
        'views/maintenance_menus.xml',
    ],
    'installable': True,
    'application': True,
}
