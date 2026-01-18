# School Management System (Odoo Module)

A specialized Odoo module developed as a practical application of Odoo Framework fundamentals, covering Data Modeling, UI Design, and Business Logic.

## Core Features
- **Data Modeling**: Implemented core models for Students, Teachers, Subjects, and Exams with relational links (Many2one, Many2many).
- **Smart Logic**: 
  - **Auto-Age**: Automatic age calculation based on birth date.
  - **Grade Validation**: Constraints to ensure scores are between 0 and 100.
  - **Result Status**: Automated "Pass/Fail" status based on exam scores.
  - **Sequences**: Automated unique ID generation for students (e.g., STU-001).
- **UI**: 
  - Organized Form & Tree views using \`notebook\` and \`page\` layouts.
  - Advanced Search views with grouping (by Class/Subject) and filtering (Pass/Fail).
- **Security**: Full access control implementation via \`ir.model.access.csv\`.

## Project Structure
- **models/**: Python files for the four core models.
- **views/**: XML definitions for Menus, Forms, and Trees.
- **data/**: Configuration for automated sequences.
- **security/**: Access rights and security rules.

## Installation
1. Add \`school_management\` to your Odoo addons path.
2. Update the App List and Install "School Management".
