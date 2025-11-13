from odoo import models, fields

class ResCompany(models.Model):
    _inherit = 'res.company'

    x_seal_image = fields.Binary(string='Sello de la empresa')
    x_seal_move = fields.Integer(string='Mover sello (px)', default=600, help='Controla la posición vertical del sello en los reportes PDF.'
    )
    x_seal_scale = fields.Integer("Tamaño del sello (%)", default=100)
