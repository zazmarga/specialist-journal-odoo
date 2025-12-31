from odoo import models, fields, api


class SpecialistTemplate(models.Model):
	_name = 'specialist.journal.template'
	_description = 'Шаблон запису спеціаліста'

	name = fields.Char(string='Назва шаблону', required=True)
	text_block = fields.Html(string='Текстовий блок', required=True)


class SpecialistJournalRecordSpecialistJournalRecord(models.Model):
	_name = 'specialist.journal.record'
	_description = 'Запис у журналі спеціаліста'
	_order = 'date desc'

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
	content = fields.Html(string='Текст запису')

	# вставка шаблонів у текст
	@api.onchange('template_ids')
	def _onchange_template_ids(self):
		if self.template_ids:
			# 1. Починаємо з поточного тексту
			new_content = self.content or ''

			# 2. Проходимо по всіх обраних шаблонах
			for template in self.template_ids:
				# 3. Додаємо текст шаблону, тільки якщо його там ще немає
				if template.text_block and template.text_block not in new_content:
					# Додаємо з новим рядком
					new_content += f"<div>{template.text_block}</div>"

			# 4. Оновлюємо поле на екрані
			self.content = new_content
