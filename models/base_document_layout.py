from odoo import models, fields

class BaseDocumentLayout(models.TransientModel):
    _inherit = 'base.document.layout'

    x_seal_image = fields.Binary(
        related='company_id.x_seal_image',
        readonly=True,
        string='Sello de la empresa'
    )

    x_seal_move = fields.Integer(
        string='Mover sello (px)',
        default=lambda self: self.env.company.x_seal_move or 600,
        help='Controla la posición vertical del sello en los reportes PDF.'
    )

    x_seal_scale = fields.Integer(
        string="Tamaño del sello (%)",
        default=lambda self: self.env.company.x_seal_scale or 100,
        help="Aumenta o reduce el tamaño del sello en los reportes. 100 = tamaño original."
    )

    def write_company_values(self):
        """Se ejecuta al guardar el diseño del documento."""
        res = super().write_company_values()
        if self.company_id:
            self.company_id.x_seal_move = self.x_seal_move
            self.company_id.x_seal_scale = self.x_seal_scale
        return res

    def document_layout_save(self):
        """También guarda los valores al presionar el botón 'Siguiente'."""
        res = super().document_layout_save()
        if self.company_id:
            self.company_id.x_seal_move = self.x_seal_move
            self.company_id.x_seal_scale = self.x_seal_scale
        return res
