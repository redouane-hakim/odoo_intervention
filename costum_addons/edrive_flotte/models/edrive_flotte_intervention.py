from odoo import models, fields, api

class EdriveFlotteIntervention(models.Model):
    _name = 'edrive.flotte.intervention'
    _description = 'Intervention'

    ref = fields.Char(string='Reference', required=True, copy=False, default='New' , )
    name = fields.Char(string='Name', required=True)
    description = fields.Text(string='Description')
    date = fields.Datetime(string='Date', default=fields.Datetime.now)
    state = fields.Selection([
        ('ouvert', 'Ouvert'),
        ('en_cours', 'En Cours'),
        ('cloturer', 'Cloturer'),
    ], string='State', default='ouvert')
    vehicule_id = fields.Many2one('stock.lot', string='Vehicule', required=True)
    type_vehicule = fields.Char(string='Type de véhicule', related='vehicule_id.vehicule_type')