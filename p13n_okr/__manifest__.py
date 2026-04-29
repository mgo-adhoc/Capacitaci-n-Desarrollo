{
    'name': 'Adhoc OKRs',
    'version': '1.0',
    'summary': 'Gestión de Objetivos y Resultados Clave',
    'author': 'ADHOC SA',
    'license': 'AGPL-3',
    'depends': ['base', 'hr', 'project'],
    'data': [
        'security/okr_security.xml',
        'security/ir.model.access.csv',
        'views/okr_okr_views.xml',
        'views/okr_objective_views.xml',
        'views/okr_key_result_views.xml',
        'views/okr_tree_views.xml',
        'views/okr_menus.xml',
        'views/task_views.xml'
    ],
    'assets': {
        'web.assets_backend': [
            'p13n_okr/static/src/js/okr_tree_view.js',
            'p13n_okr/static/src/xml/okr_tree_view.xml',
        ],
    },
    'installable': True,
    'application': True,
}
