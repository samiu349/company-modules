import logging
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
from odoo import api, fields, models, _

_logger = logging.getLogger(__name__)


class SalePersonWiseSaleReport(models.TransientModel):
    _name = 'sale.person.wise.sale.report'
    _description = "Sale Person Wise Sale Report"

    start_date = fields.Date(
        string="Start Date",
        default=lambda self: datetime.today().replace(day=1)
    )

    @api.model
    def _default_end_date(self):
        first = datetime.today().replace(day=1)
        last = first + relativedelta(months=1) + timedelta(days=-1)
        return last

    end_date = fields.Date(
        string="End Date",
        default=_default_end_date
    )

    report_type = fields.Selection([
        ('sale_person', "Sale Person Wise"),
        ('sale_team', "Sale Team Wise"),
        ('sale_division', "Sale Division Wise"),
        ('sale_project', "Sale Project Wise"),
    ], string="Report Type", default='sale_person')

    sale_person = fields.Many2many(
        'res.users',
        string="Sale Person"
    )
    sale_team = fields.Many2many(
        'crm.team',
        string="Sales Team"
    )
    analytic_account_id = fields.Many2many(
        'account.analytic.account',
        string="Analytic Account"
    )

    # 🔑 Odoo 18 replacement for analytic_tag_id
    analytic_distribution = fields.Json(
        string="Analytic Distribution",
        store=False
    )
