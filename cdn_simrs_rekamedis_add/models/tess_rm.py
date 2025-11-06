from odoo import _, api, fields, models

class TessRm(models.Model):
    _name           = 'cdn.tess.rm'
    _description    = 'Tess Rm'
    _inherits       = {
        'cdn.erm.base': 'rm_base_id',
        }
    _inherit        = [
        'mail.thread', 
        'mail.activity.mixin',
        'cdn.erm.mixin'
        ]
    rm_base_id      = fields.Many2one(comodel_name='cdn.erm.base', string='RM', required=True, ondelete='cascade')


    tess = fields.Char(string='Tess')