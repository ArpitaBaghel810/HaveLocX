from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Student, Company, Application, DuplicateLog
from functools import wraps

bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.email != 'admin@hireinsight.com':
            flash('Access denied. Admin only.', 'danger')
            return redirect(url_for('student.dashboard'))
        return f(*args, **kwargs)
    return decorated_function

@bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    total_students = Student.query.count()
    total_companies = Company.query.count()
    total_applications = Application.query.count()
    duplicate_attempts = DuplicateLog.query.count()
    
    recent_applications = Application.query.order_by(Application.applied_date.desc()).limit(10).all()
    
    return render_template('admin/dashboard.html',
                         total_students=total_students,
                         total_companies=total_companies,
                         total_applications=total_applications,
                         duplicate_attempts=duplicate_attempts,
                         recent_applications=recent_applications)

@bp.route('/students')
@login_required
@admin_required
def students():
    students = Student.query.all()
    return render_template('admin/students.html', students=students)

@bp.route('/student/<int:student_id>')
@login_required
@admin_required
def student_detail(student_id):
    student = Student.query.get_or_404(student_id)
    applications = Application.query.filter_by(student_id=student_id).all()
    return render_template('admin/student_detail.html', student=student, applications=applications)

@bp.route('/companies')
@login_required
@admin_required
def companies():
    companies = Company.query.all()
    return render_template('admin/companies.html', companies=companies)

@bp.route('/company/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_company():
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        package = request.form.get('package')
        required_skills = request.form.get('required_skills')
        
        company = Company(
            name=name,
            description=description,
            package=package,
            required_skills=required_skills
        )
        
        db.session.add(company)
        db.session.commit()
        
        flash('Company added successfully!', 'success')
        return redirect(url_for('admin.companies'))
    
    return render_template('admin/add_company.html')

@bp.route('/company/edit/<int:company_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_company(company_id):
    company = Company.query.get_or_404(company_id)
    
    if request.method == 'POST':
        company.name = request.form.get('name')
        company.description = request.form.get('description')
        company.package = request.form.get('package')
        company.required_skills = request.form.get('required_skills')
        
        db.session.commit()
        flash('Company updated successfully!', 'success')
        return redirect(url_for('admin.companies'))
    
    return render_template('admin/edit_company.html', company=company)

@bp.route('/company/delete/<int:company_id>', methods=['POST'])
@login_required
@admin_required
def delete_company(company_id):
    company = Company.query.get_or_404(company_id)
    db.session.delete(company)
    db.session.commit()
    flash('Company deleted successfully!', 'success')
    return redirect(url_for('admin.companies'))

@bp.route('/applications')
@login_required
@admin_required
def applications():
    applications = Application.query.all()
    return render_template('admin/applications.html', applications=applications)

@bp.route('/duplicate-logs')
@login_required
@admin_required
def duplicate_logs():
    logs = DuplicateLog.query.order_by(DuplicateLog.attempted_date.desc()).all()
    return render_template('admin/duplicate_logs.html', logs=logs)

@bp.route('/analytics')
@login_required
@admin_required
def analytics():
    # Get skill distribution
    students = Student.query.all()
    all_skills = []
    for student in students:
        all_skills.extend(student.get_skills_list())
    
    skill_counts = {}
    for skill in all_skills:
        if skill:
            skill_counts[skill] = skill_counts.get(skill, 0) + 1
    
    # Get company-wise applications
    companies = Company.query.all()
    company_apps = []
    for company in companies:
        company_apps.append({
            'name': company.name,
            'count': Application.query.filter_by(company_id=company.id).count()
        })
    
    return render_template('admin/analytics.html', 
                         skill_counts=skill_counts,
                         company_apps=company_apps)