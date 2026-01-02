from odoo import models, fields, api, _
from odoo.exceptions import UserError


class SpecialistJournalReportWizard(models.TransientModel):
	_name = 'specialist.journal.report.wizard'
	_description = 'Майстер звіту журналу'

	partner_id = fields.Many2one(
		'res.partner',
		string='Клієнт',
		required=True
	)
	date_from = fields.Datetime(string='З дати')
	date_to = fields.Datetime(string='По дату')

	def action_print_report(self):
		# 1. Формуємо фільтр (domain)
		domain = [('partner_id', '=', self.partner_id.id)]
		if self.date_from:
			domain.append(('date', '>=', self.date_from))
		if self.date_to:
			domain.append(('date', '<=', self.date_to))

		# 2. Шукаємо записи в базі
		records = self.env['specialist.journal.record'].search(domain, order='date asc')

		if not records:
			raise UserError(_("За вказаний період записів для цього клієнта не знайдено."))

		# 3. Передаємо дані у звіт
		# Ми передаємо ID записів та додаткові параметри для заголовка
		data = {
			'ids': records.ids,
			'model': 'specialist.journal.record',
			'form': {
				'partner_name': self.partner_id.name,
				'date_from': self.date_from,
				'date_to': self.date_to,
			}
		}

		return self.env.ref('specialist_journal.action_report_journal_filtered').report_action(records, data=data)
