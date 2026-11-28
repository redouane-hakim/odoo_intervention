from odoo import api, fields, models


class StockLot(models.Model):
    _inherit = "stock.lot"


    name = fields.Char(string='Numéro d\'immatriculation', 
    required=True , copy=False ,compute=False, help="Numéro d'immatriculation du véhicule")
    product_id = fields.Many2one(default=lambda self: self.env['product.product'].search([('name', 'ilike', 'Vehicule')], limit=1))
    vehicule_type = fields.Char(string='Type de véhicule', required=True, help="Type de véhicule")