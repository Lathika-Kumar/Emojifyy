from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import cv2
import numpy as np
import base64

# Suppress TensorFlow/absl startup logs
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['ABSL_CPP_MIN_LOG_LEVEL'] = '2'

try:
    from deepface import DeepFace
except ModuleNotFoundError:
    DeepFace = None

EMOTION_TO_EMOJI = {
    'angry': '😠',
    'disgust': '🤢',
    'fear': '😨',
    'happy': '😊',
    'sad': '😞',
    'surprise': '😲',
    'neutral': '😐'
}

RECOMMENDATIONS = {
    'Songs': {
        'angry': ['Eye of the Tiger - Survivor', 'Smells Like Teen Spirit - Nirvana', 'Run the World (Girls) - Beyoncé'],
        'disgust': ['Creep - Radiohead', 'Bad Guy - Billie Eilish', 'Toxic - Britney Spears'],
        'fear': ['Believer - Imagine Dragons', 'Demons - Imagine Dragons', 'Bad Blood - Taylor Swift'],
        'happy': ['Happy - Pharrell Williams', 'Can’t Stop the Feeling! - Justin Timberlake', 'Shake It Off - Taylor Swift'],
        'sad': ['Someone Like You - Adele', 'Fix You - Coldplay', 'Yesterday - The Beatles'],
        'surprise': ['Uptown Funk - Mark Ronson ft. Bruno Mars', 'Roar - Katy Perry', 'Don’t Start Now - Dua Lipa'],
        'neutral': ['Viva La Vida - Coldplay', 'Adventure of a Lifetime - Coldplay', 'Radioactive - Imagine Dragons']
    },
    'Movies': {
        'angry': ['Gladiator', 'Mad Max: Fury Road', 'John Wick'],
        'disgust': ['Get Out', 'A Clockwork Orange', 'Se7en'],
        'fear': ['The Conjuring', 'Hereditary', 'A Quiet Place'],
        'happy': ['La La Land', 'The Intouchables', 'The Grand Budapest Hotel'],
        'sad': ['The Pursuit of Happyness', 'Manchester by the Sea', 'The Green Mile'],
        'surprise': ['Inception', 'The Prestige', 'Parasite'],
        'neutral': ['The Shawshank Redemption', 'Forrest Gump', 'Interstellar']
    },
    'Series': {
        'angry': ['Breaking Bad', 'Peaky Blinders', 'The Witcher'],
        'disgust': ['Black Mirror', 'Mindhunter', 'The Handmaid’s Tale'],
        'fear': ['Stranger Things', 'The Haunting of Hill House', 'Hannibal'],
        'happy': ['Ted Lasso', 'The Good Place', 'Brooklyn Nine-Nine'],
        'sad': ['This Is Us', 'The Crown', 'Friday Night Lights'],
        'surprise': ['Westworld', 'Dark', 'Black Mirror'],
        'neutral': ['Sherlock', 'Stranger Things', 'Money Heist']
    }
}

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if DeepFace is None:
        return jsonify({'error': 'DeepFace not installed'}), 400

    try:
        data = request.json
        if not data or 'image' not in data:
            return jsonify({'error': 'No image data provided'}), 400
            
        image_data = data['image'].split(',')[1]
        image_bytes = base64.b64decode(image_data)
        np_arr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        if img is None:
            return jsonify({'error': 'Invalid image data'}), 400

        analysis = DeepFace.analyze(img, actions=['emotion'], enforce_detection=False, silent=True)
        if isinstance(analysis, list) and analysis:
            analysis = analysis[0]
        
        # DeepFace returns 'emotion' dict with scores, not 'dominant_emotion'
        if 'emotion' in analysis:
            emotion_scores = analysis['emotion']
            emotion = max(emotion_scores, key=emotion_scores.get)
            confidence = int(emotion_scores[emotion])
        else:
            emotion = 'neutral'
            confidence = 0

        emoji = EMOTION_TO_EMOJI.get(emotion, '🤔')
        category = data.get('category', 'Songs')
        suggestions = RECOMMENDATIONS.get(category, {}).get(emotion, [])

        return jsonify({
            'emotion': emotion,
            'emoji': emoji,
            'confidence': confidence,
            'recommendations': suggestions
        })
    except Exception as e:
        print(f"Error in emotion analysis: {str(e)}")
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)
                         