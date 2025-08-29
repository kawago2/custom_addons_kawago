# -*- coding: utf-8 -*-

from odoo import models, api, fields, _
from odoo.exceptions import ValidationError

class ProjectTask(models.Model):
    _inherit = 'project.task'
    
    code = fields.Char(
        string='Task Code',
        help="Unique task code in the format PROJECTCODE-XXXX")
    
    x_task_type = fields.Selection([
        ('task', 'Task'),
        ('bug', 'Bug'),
        ('enhancement', 'Enhancement'),
        ('feature', 'Feature')
    ], string='Type', default='task', required=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('project_id'):
                project = self.env['project.project'].browse(vals['project_id'])
                if project.sequence_id:
                    sequence_code = project.sequence_id.code
                    vals['code'] = self.env['ir.sequence'].next_by_code(sequence_code)
                    
        return super(ProjectTask, self).create(vals_list)
