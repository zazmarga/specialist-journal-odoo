from odoo import models, fields, api


class SpecialistTemplate(models.Model):
	_name = 'specialist.journal.template'
	_description = 'Шаблон запису спеціаліста'
	_order = 'name asc'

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
	template_id = fields.Many2one(
		'specialist.journal.template',
		string="Додати шаблон"
	)
	content = fields.Html(string='Текст запису')

	# вставка шаблону у текст
	@api.onchange('template_id')
	def _onchange_template_id(self):
		# Якщо нічого не вибрано (або ми щойно очистили поле), нічого не робимо
		if not self.template_id:
			return

		# Беремо текст з вибраного шаблону
		template_text = self.template_id.text_block or ''

		if template_text:
			# Форматуємо: додаємо відступи
			formatted_addition = f"<p>{template_text}</p>"

			# Додаємо до існуючого тексту
			if not self.content:
				self.content = formatted_addition
			else:
				# Склеюємо старий текст з новим
				self.content = f"{self.content}{formatted_addition}"

		# очищуємо вибір, щоб можна було вибрати знову
		self.template_id = False


# Додати до стандартної картки клієнта список його записів у журналі
class ResPartner(models.Model):
	_inherit = 'res.partner'

	journal_record_ids = fields.One2many(
		'specialist.journal.record',
		'partner_id',
		string='Записи в журналі'
	)
