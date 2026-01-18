from odoo import models, fields


class SchoolSubject(models.Model):
    _name = 'school.subject'
    _description = 'المواد الدراسية'

    # Subject name
    name = fields.Char(string='اسم المادة', required=True)

    # Number of sessions or classes
    credits = fields.Integer(string='عدد الحصص')

    # Teacher responsible for the subject
    teacher_id = fields.Many2one(
        'school.teacher',
        string='المشرف على المادة'
    )
