# -*- coding: utf-8 -*-
# from odoo import http


# class FleetPlus(http.Controller):
#     @http.route('/fleet_plus/fleet_plus', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/fleet_plus/fleet_plus/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('fleet_plus.listing', {
#             'root': '/fleet_plus/fleet_plus',
#             'objects': http.request.env['fleet_plus.fleet_plus'].search([]),
#         })

#     @http.route('/fleet_plus/fleet_plus/objects/<model("fleet_plus.fleet_plus"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('fleet_plus.object', {
#             'object': obj
#         })

