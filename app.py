from flask import Flask, render_template, request, redirect, url_for
import os
from DAL import init_db, get_all_projects, insert_project

app = Flask(__name__)

# Ensure the database exists
init_db(seed=True)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/projects')
def projects():
    projects = get_all_projects()
    return render_template('projects.html', projects=projects)


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    # Repurpose contact page to also serve as Add Project form POST target
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        image = request.form.get('imageFileName') or None
        if title:
            insert_project(title, description, image)
            return redirect(url_for('projects'))
    return render_template('contact.html')


if __name__ == '__main__':
    # When running from this script directly, set debug mode on for development
    app.run(debug=True)
