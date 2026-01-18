from odoo import models, fields


class SchoolTeacher(models.Model):
    _name = 'school.teacher'
    _description = 'سجل المعلمين'

    # Teacher full name
    name = fields.Char(string='اسم المعلم', required=True)

    # Teacher contact phone number
    phone = fields.Char(string='رقم الهاتف')

    # Subjects taught by the teacher
    subject_ids = fields.Many2many(
        'school.subject',
        string='المواد التي يدرسها'
    )
