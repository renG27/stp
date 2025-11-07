# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import UserError

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    source_document_model = fields.Char(
        compute='_compute_source_document_model',
        string="Source Document Model"
    )

    @api.depends('origin')
    def _compute_source_document_model(self):
        """
        Determines the model of the source document based on the 'origin' field.
        """
        for picking in self:
            picking.source_document_model = False
            if picking.origin:
                if self.env['sale.order'].search_count([('name', '=', picking.origin)]) > 0:
                    picking.source_document_model = 'sale.order'
                elif self.env['purchase.order'].search_count([('name', '=', picking.origin)]) > 0:
                    picking.source_document_model = 'purchase.order'
                # ADDED: Check for Manufacturing Order
                elif self.env['mrp.production'].search_count([('name', '=', picking.origin)]) > 0:
                    picking.source_document_model = 'mrp.production'

    def action_view_source_document(self):
        """
        This method is called by the button.
        It finds the source document and returns an action to open its form view.
        """
        self.ensure_one()

        source_doc = None
        if self.source_document_model == 'sale.order':
            source_doc = self.env['sale.order'].search([('name', '=', self.origin)], limit=1)
        elif self.source_document_model == 'purchase.order':
            source_doc = self.env['purchase.order'].search([('name', '=', self.origin)], limit=1)
        # ADDED: Case for Manufacturing Order
        elif self.source_document_model == 'mrp.production':
            source_doc = self.env['mrp.production'].search([('name', '=', self.origin)], limit=1)

        if not source_doc:
            return

        return {
            'type': 'ir.actions.act_window',
            'name': 'Source Document',
            'res_model': self.source_document_model,
            'res_id': source_doc.id,
            'view_mode': 'form',
            'views': [[False, 'form']],
        }

    def copy(self, default=None):
        """
        This function is called when a user clicks 'Duplicate'.
        We override it to prevent the action and show a warning message.
        """
        raise UserError("Duplicating a transfer (Receipt/Delivery Order) is not allowed.")