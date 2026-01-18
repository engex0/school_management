from odoo import models, fields, api
from odoo.exceptions import ValidationError

class SchoolExam(models.Model):
    _name = 'school.exam'
    _description = 'سجل الاختبارات والدرجات'

    # Exam title
    name = fields.Char(string='عنوان الاختبار', required=True)

    # Related student
    student_id = fields.Many2one('school.student', string='الطالب', required=True)

    # Related subject
    subject_id = fields.Many2one('school.subject', string='المادة', required=True)
    
    # Teacher responsible for correcting the exam
    teacher_id = fields.Many2one(
        'school.teacher', 
        string='المعلم المصحح', 
        store=True
    )
    
    # Exam score
    score = fields.Float(string='الدرجة')

    # Exam result status (pass / fail), computed automatically
    state = fields.Selection([
        ('pass', 'ناجح'),
        ('fail', 'راسب')
    ], string='الحالة', compute='_compute_state', store=True)

    @api.onchange('subject_id')
    def _onchange_subject_id(self):
        # Automatically set the teacher based on the selected subject
        if self.subject_id and self.subject_id.teacher_id:
            self.teacher_id = self.subject_id.teacher_id

    @api.constrains('score')
    def _check_score_range(self):
        # Validate that the score is between 0 and 100
        for record in self:
            if record.score < 0 or record.score > 100:
                raise ValidationError("عذراً! يجب أن تكون الدرجة بين 0 و 100 فقط.")

    @api.depends('score')
    def _compute_state(self):
        # Compute exam result based on the score
        for record in self:
            if record.score >= 50:
                record.state = 'pass'
            else:
                record.state = 'fail'
