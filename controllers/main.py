from odoo import http
from odoo.http import request

class WebsitePartners(http.Controller):
    @http.route(['/gallery'], type='http',auth='public',website=True)
    def partners_gallery (self,**kw) :
        partners = request.env['res.partner'].search([])
        value ={
        'partners': partners
        }
        return request.render('res_partner_website.gallery',value)