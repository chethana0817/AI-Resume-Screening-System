from flask import Flask, render_template, request, redirect, url_for
import os
import sys

# Add parent directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from werkzeug.utils import secure_filename
from src.resume_parser import parse_resume
from src.skill_extractor import extract_skills, load_skills
from src.matcher import match_skills

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'resumes/'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

skills_list = load_skills()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Handle file upload
        if 'resume' not in request.files:
            return redirect(request.url)
        file = request.files['resume']
        if file.filename == '':
            return redirect(request.url)
        if file and file.filename.lower().endswith('.pdf'):
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)

            # Parse resume
            text = parse_resume(file_path)

            # Extract skills
            extracted_skills = extract_skills(text, skills_list)

            # Get required skills
            required_skills = request.form.getlist('required_skills')

            # Match
            matched, missing, score = match_skills(extracted_skills, required_skills)

            return render_template('results.html', score=score, extracted_skills=extracted_skills, matched_skills=matched, missing_skills=missing)

    return render_template('index.html', skills=skills_list)

if __name__ == '__main__':
    app.run(debug=True)