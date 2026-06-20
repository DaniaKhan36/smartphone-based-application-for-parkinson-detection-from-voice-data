from flask import Flask, render_template, request, send_file
import librosa
import noisereduce as nr
import soundfile as sf
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Folder to save uploaded files temporarily
UPLOAD_FOLDER = 'uploads'
PROCESSED_FOLDER = 'processed_files'
ALLOWED_EXTENSIONS = {'mp3', 'wav'}

# Ensure upload folders exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# Serve the index.html file and handle form submission (POST)
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Handle file upload and processing
        if 'file' not in request.files:
            return "No file part", 400

        file = request.files['file']

        if file.filename == '':
            return "No selected file", 400

        if file and allowed_file(file.filename):
            # Save the uploaded file with a secure filename
            filename = secure_filename(file.filename)
            input_path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(input_path)

            try:
                # Load the audio file (Librosa works with both mp3 and wav)
                y, sr = librosa.load(input_path, sr=None)

                # Perform noise reduction
                cleaned_audio = nr.reduce_noise(y=y, sr=sr)

                # Save the cleaned audio to a new file
                output_filename = f"cleaned_{filename}"
                output_path = os.path.join(PROCESSED_FOLDER, output_filename)
                sf.write(output_path, cleaned_audio, sr)

                # Return the processed file for download
                return send_file(output_path, as_attachment=True, download_name=output_filename)

            except Exception as e:
                return f"Error processing the audio: {e}", 500

        else:
            return "Invalid file type. Only mp3 and wav files are allowed.", 400

    return render_template('index.html')  # This renders your index.html template


# Allowed file extensions for upload
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
