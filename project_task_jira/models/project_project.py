# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class ProjectProject(models.Model):
    _inherit = 'project.project'

    code = fields.Char(
        string='Project Code',
        required=True,
        copy=False,
        default=lambda self: _('NEW'),
        help="A unique code for the project, e.g., 'DU'")

    # Field to hold the reference to the task sequence
    sequence_id = fields.Many2one(
        'ir.sequence',
        string='Task Sequence',
        copy=False,
        help="Internal sequence object for tasks of this project.")

    @api.constrains('code')
    def _check_code_format(self):
        for rec in self:
            if rec.code and len(rec.code) > 10:
                raise ValidationError(_("Project Code must be 1-10 characters long."))
            if not rec.code.isalnum():
                raise ValidationError(_("Project Code must be alphanumeric."))
    
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('code', 'NEW') == 'NEW' or not vals.get('code'):
                # Handle cases where code is not provided or is default
                vals['code'] = self.env['ir.sequence'].next_by_code('project.code')
            
            # Create a sequence for tasks in this project
            vals['sequence_id'] = self.env['ir.sequence'].create({
                'name': vals['code'] + ' Task Sequence',
                'code': 'task.sequence.' + vals['code'],
                'prefix': vals['code'] + '-',
                'padding': 4,
            }).id
        return super(ProjectProject, self).create(vals_list)