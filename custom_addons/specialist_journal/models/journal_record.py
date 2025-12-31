from odoo import models, fields, api


class SpecialistTemplate(models.Model):
	_name = 'specialist.journal.template'
	_description = 'Шаблон запису спеціаліста'

	name = fields.Char(string='Назва шаблону', required=True)
	text_block = fields.Html(string='Текстовий блок', required=True)


class SpecialistJournalRecord(models.Model):
	_name = 'specialist.journal.record'
	_description = 'Запис у журналі спеціаліста'
	_order = 'data desc'

	date = fields.Datetime(string='Дата', required=True, default=fields.Datetime.now)
	user_id = fields.Many2one(
		'res.users',
		string='Спеціаліст',
		readonly=True,
		default=lambda self: self.env.user
	)
	partner_id = fields.Many2one(
		'res.partner',
		string='Клієнт',
		required=True,
		ondelete='cascade'
	)
	template_ids = fields.Many2many(
		'specialist.journal.template',
		string='Вибрати шаблони'
	)
