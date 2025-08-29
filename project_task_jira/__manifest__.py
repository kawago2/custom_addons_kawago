# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    'name': "Project Task Jira",
    'summary': """
        Create a unique sequence for tasks based on project code.""",
    'description': """
        This module extends Project and Task models to allow
        for automatic task numbering in a Jira-like format (e.g., DU-0001).
    """,
    'author': "Your Name",
    'website': "[https://www.your-website.com](https://www.your-website.com)",
    'category': 'Project Management',
    'version': '17.0.1.0.0',
    'depends': ['project'],
    'data': [
        'views/project_views.xml',
        'views/project_task_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
