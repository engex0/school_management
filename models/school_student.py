from odoo import models, fields, api
from datetime import date


class SchoolStudent(models.Model):
    _name = 'school.student'
    _description = 'سجل الطلاب'

    # Student basic information
    name = fields.Char(string='اسم الطالب', required=True)
    image = fields.Binary(string="صورة الطالب")
    birth_date = fields.Date(string='تاريخ الميلاد')

    # Student gender selection
    gender = fields.Selection([
        ('male', 'ذكر'),
        ('female', 'أنثى')
    ], string='الجنس', default='male')

    # Student class information
    student_class = fields.Char(string='الصف الدراسي')
    
    # Student registration and tracking number
    registration_number = fields.Char(
        string='رقم القيد',
        required=True,
        copy=False,
        readonly=True,
        default='جديد'
    )

    # Related exam records for the student
    exam_ids = fields.One2many(
        'school.exam',
        'student_id',
        string='سجل الاختبارات'
    )

    # Computed student age
    age = fields.Integer(
        string='العمر',
        compute='_compute_age',
        store=True
    )

    @api.depends('birth_date')
    def _compute_age(self):
        # Calculate student age based on birth date
        for record in self:
            if record.birth_date:
                today = date.today()
                record.age = today.year - record.birth_date.year - (
                    (today.month, today.day) <
                    (record.birth_date.month, record.birth_date.day)
                )
            else:
                record.age = 0

    @api.model
    def create(self, vals):
        # Generate registration number using sequence
        if vals.get('registration_number', 'جديد') == 'جديد':
            vals['registration_number'] = (
                self.env['ir.sequence']
                .next_by_code('school.student') or 'جديد'
            )
        return super(SchoolStudent, self).create(vals)
