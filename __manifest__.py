{
    'name': 'School Management',  
    'version': '7.0',             
    'summary': 'نظام إدارة المدرسة - مشروع تدريبي', 
    'category': 'Education',      
    'author': 'Eng<Abdulmuain',       
    'depends': ['base'],          
    
    
'data': [
    'security/security.xml',
    'security/ir.model.access.csv',
    'data/ir_sequence_data.xml',
    'views/student_views.xml',
    'views/teacher_views.xml',
    'views/subject_views.xml',
    'views/exam_views.xml',
    'views/menus.xml',
],

    'installable': True,         
    'application': True,          
    'auto_install': False,        
}
