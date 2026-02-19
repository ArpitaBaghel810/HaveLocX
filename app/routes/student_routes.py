from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Company, Application, DuplicateLog
from app.utils.skill_analyzer import analyze_skill_gap

bp = Blueprint('student', __name__, url_prefix='/student')

@bp.route('/dashboard')
@login_required
def dashboard():
    applications = Application.query.filter_by(student_id=current_user.id).all()
    companies = Company.query.limit(5).all()
    return render_template('student/dashboard.html', 
                         applications=applications, 
                         companies=companies)

@bp.route('/companies')
@login_required
def companies():
    companies = Company.query.all()
    return render_template('student/companies.html', companies=companies)

@bp.route('/company/<int:company_id>')
@login_required
def company_detail(company_id):
    company = Company.query.get_or_404(company_id)
    
    # Check if already applied
    applied = Application.query.filter_by(
        student_id=current_user.id, 
        company_id=company_id
    ).first() is not None
    
    # Analyze skill gap
    skill_analysis = analyze_skill_gap(
        current_user.skills, 
        company.required_skills
    )
    
    return render_template('student/company_detail.html', 
                         company=company, 
                         applied=applied,
                         skill_analysis=skill_analysis)

@bp.route('/apply/<int:company_id>', methods=['POST'])
@login_required
def apply(company_id):
    company = Company.query.get_or_404(company_id)
    
    # Check if already applied
    existing = Application.query.filter_by(
        student_id=current_user.id, 
        company_id=company_id
    ).first()
    
    if existing:
        flash('You have already applied to this company!', 'warning')
        return redirect(url_for('student.company_detail', company_id=company_id))
    
    # Create application
    application = Application(student_id=current_user.id, company_id=company_id)
    
    try:
        db.session.add(application)
        db.session.commit()
        flash(f'Successfully applied to {company.name}!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error applying to company. Please try again.', 'danger')
    
    return redirect(url_for('student.company_detail', company_id=company_id))

@bp.route('/my-applications')
@login_required
def my_applications():
    applications = Application.query.filter_by(student_id=current_user.id).all()
    return render_template('student/my_applications.html', applications=applications)

@bp.route('/skill-gap-analysis')
@login_required
def skill_gap_analysis():
    companies = Company.query.all()
    analysis_results = []
    
    for company in companies:
        analysis = analyze_skill_gap(current_user.skills, company.required_skills)
        analysis_results.append({
            'company': company,
            'analysis': analysis
        })
    
    # Sort by match percentage (highest first)
    analysis_results.sort(key=lambda x: x['analysis']['match_percentage'], reverse=True)
    
    return render_template('student/skill_gap.html', analysis_results=analysis_results)

@bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        # Update profile fields
        current_user.full_name = request.form.get('full_name', current_user.full_name)
        current_user.skills = request.form.get('skills', current_user.skills)
        current_user.branch = request.form.get('branch', current_user.branch)
        current_user.course = request.form.get('course', current_user.course)
        current_user.gender = request.form.get('gender', current_user.gender)
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('student.profile'))
    
    # Pass the current_user as 'student' to the template
    return render_template('student/profile.html', student=current_user)

@bp.route('/profile/update', methods=['POST'])
@login_required
def update_profile():
    if request.method == 'POST':
        # Update basic info
        current_user.full_name = request.form.get('full_name', current_user.full_name)
        current_user.skills = request.form.get('skills', current_user.skills)
        
        # Handle profile picture upload
        if 'profile_pic' in request.files:
            file = request.files['profile_pic']
            if file and file.filename:
                # Save file logic here
                from werkzeug.utils import secure_filename
                import os
                from flask import current_app
                
                filename = secure_filename(f"user_{current_user.id}_{file.filename}")
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                current_user.profile_pic = filename
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
    
    return redirect(url_for('student.profile'))

@bp.route('/request-verification')
@login_required
def request_verification():
    current_user.verification_status = 'Requested'
    db.session.commit()
    flash('Verification request sent to placement team!', 'info')
    return redirect(url_for('student.profile'))
