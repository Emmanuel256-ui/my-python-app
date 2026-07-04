import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 1. Define the storage pathways inside the static folder
BASE_DIR = os.path.join('static', 'dellife')
FORMULA_DIR = os.path.join(BASE_DIR, 'Formulas')
PDF_DIR = os.path.join(BASE_DIR, 'PDFs')

# 2. Make sure the folders exist on your hard drive immediately upon launch
for path in [FORMULA_DIR, PDF_DIR]:
    if not os.path.exists(path):
        os.makedirs(path)

def load_del_life_library():
    """Scans the storage folders and groups files by their type."""
    # Look for formulas (images only)
    formulas = [f for f in os.listdir(FORMULA_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
    # Look for textbooks (PDFs only)
    pdfs = [f for f in os.listdir(PDF_DIR) if f.lower().endswith('.pdf')]
    return formulas, pdfs

# 3. Web Route: Loads the homepage and sends it the list of files
@app.route('/')
def index():
    formulas, pdfs = load_del_life_library()
    return render_template('index.html', formulas=formulas, pdfs=pdfs)

# 4. Web Route: Handles the incoming file stream when the upload button is clicked
@app.route('/upload', methods=['POST'])
def upload_file():
    # If the user clicks upload without choosing a file, send them back
    if 'physics_file' not in request.files:
        return redirect(url_for('index'))
        
    file = request.files['physics_file']
    
    if file.filename == '':
        return redirect(url_for('index'))
        
    if file:
        filename = file.filename
        # Smart Router: Read the file suffix extension to sort it
        if filename.lower().endswith('.pdf'):
            target_path = os.path.join(PDF_DIR, filename)
            file.save(target_path)
        elif filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
            target_path = os.path.join(FORMULA_DIR, filename)
            file.save(target_path)
            
    # Refresh the page so the newly added file immediately appears on screen
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)