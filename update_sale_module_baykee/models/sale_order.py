from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = "sale.order"

    analytic_account_id = fields.Many2one(
        "account.analytic.account",
        string="Analytic Account"
    )



class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    analytic_account_id = fields.Many2one(
        "account.analytic.account",
        string="Analytic Account",
        compute="_compute_analytic_account_id",
        store=True,
        readonly=True
    )

    @api.depends("order_id.analytic_account_id")
    def _compute_analytic_account_id(self):
        """Copy analytic account from order to lines"""
        for line in self:
            line.analytic_account_id = line.order_id.analytic_account_id
