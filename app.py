from flask import Flask, render_template, request, redirect, url_for, flash
import csv

app = Flask(__name__)
app.secret_key = "secret"

# Paths to CSV files
STUDENTS_CSV = 'data/students.csv'
SUBJECTS_CSV = 'data/subjects.csv'
RESULTS_CSV = 'data/results.csv'

# Utility function to read CSV files
def read_csv(file_path):
    with open(file_path, mode='r') as file:
        return list(csv.DictReader(file))

# Utility function to write to CSV files
def write_csv(file_path, data, fieldnames):
    with open(file_path, mode='a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writerow(data)

@app.route('/')
def index():
    return render_template('index.html')

# Admin Login
@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == "admin" and password == "admin":
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid Credentials')
    return render_template('admin_login.html')

@app.route('/admin_dashboard')
def admin_dashboard():
    return render_template('admin_dashboard.html')

# Student Login
@app.route('/student_login', methods=['GET', 'POST'])
def student_login():
    if request.method == 'POST':
        name = request.form['name']
        reg_number = request.form['reg_number']
        students = read_csv(STUDENTS_CSV)
        for student in students:
            if student['name'] == name and student['reg_number'] == reg_number:
                return redirect(url_for('view_result', reg_number=reg_number))
        flash('Student not found or incorrect registration number')
    return render_template('student_login.html')

@app.route('/view_result/<reg_number>')
def view_result(reg_number):
    results = read_csv(RESULTS_CSV)
    subjects = read_csv(SUBJECTS_CSV)
    student_results = [res for res in results if res['reg_number'] == reg_number]
    return render_template('view_result.html', results=student_results, subjects=subjects)

# Admin: Add Student
@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        reg_number = request.form['reg_number']
        write_csv(STUDENTS_CSV, {'name': name, 'reg_number': reg_number}, ['name', 'reg_number'])
        flash('Student added successfully!')
        return redirect(url_for('admin_dashboard'))
    return render_template('add_student.html')

# Admin: Add Subject
@app.route('/add_subject', methods=['GET', 'POST'])
def add_subject():
    if request.method == 'POST':
        subject_code = request.form['subject_code']
        subject_name = request.form['subject_name']
        write_csv(SUBJECTS_CSV, {'subject_code': subject_code, 'subject_name': subject_name}, ['subject_code', 'subject_name'])
        flash('Subject added successfully!')
        return redirect(url_for('admin_dashboard'))
    return render_template('add_subject.html')

# Admin: Add Result
@app.route('/add_result', methods=['GET', 'POST'])
def add_result():
    if request.method == 'POST':
        reg_number = request.form['reg_number']
        subject_code = request.form['subject_code']
        grade = request.form['grade']
        write_csv(RESULTS_CSV, {'reg_number': reg_number, 'subject_code': subject_code, 'grade': grade}, ['reg_number', 'subject_code', 'grade'])
        flash('Result added successfully!')
        return redirect(url_for('admin_dashboard'))
    return render_template('add_result.html')

if __name__ == '__main__':
    app.run(debug=True)
