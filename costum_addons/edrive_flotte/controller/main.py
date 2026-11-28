from odoo import http
from odoo.http import request

class EdriveFlotteController(http.Controller):
    @http.route('/edrive_flotte/interventions/api', type='json', auth='bearer' , methods=['POST'], csrf=False)
    def get_interventions(self, **kwargs):
        interventions = request.env['edrive.flotte.intervention'].sudo().search([])
        data = []
        for intervention in interventions:
            data.append({
                'ref': intervention.ref,
                'description': intervention.description,
                'date': intervention.date,
                'state': intervention.state,
                'vehicule_immatriculation': intervention.vehicule_id.name,
            })
        return data
