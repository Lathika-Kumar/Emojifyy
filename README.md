# 😊 Emojifyy — AI Mood Recognition & Smart Recommendations

A professional web application that uses artificial intelligence to analyze facial expressions and provide personalized entertainment recommendations (songs, movies, or series) based on detected emotions.

---

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [How It Works](#how-it-works)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Emotion Categories](#emotion-categories)
- [API Endpoints](#api-endpoints)

---

## 🎯 Overview

**Emojifyy** is an intelligent emotion recognition platform that:
- **Detects facial emotions** in real-time using your webcam
- **Analyzes mood patterns** with DeepFace AI technology
- **Recommends content** tailored to your current emotional state
- **Provides a premium UI** with smooth animations and modern design

Perfect for users who want personalized entertainment suggestions based on their mood!

---

## ✨ Features

### Core Features
- **Real-time Facial Analysis** - Processes camera feed every 2 seconds
- **7 Emotion Detection** - Angry, Disgust, Fear, Happy, Sad, Surprise, Neutral
- **Smart Recommendations** - Songs, Movies, or Series based on detected emotion
- **Live Emoji Feedback** - Animated emoji that changes with your mood
- **Professional UI** - Modern glassmorphism design with smooth animations

### Technical Features
- **CORS Support** - Cross-Origin Resource Sharing enabled
- **Error Handling** - Graceful error management with user-friendly messages
- **Responsive Design** - Works on desktop, tablet, and mobile devices
- **High Performance** - Optimized image processing and analysis
- **Status Indicators** - Real-time feedback on camera and analysis status

---

## 🛠 Tech Stack

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with gradients, animations, and glassmorphism
- **JavaScript (ES6+)** - Real-time camera capture and API communication
- **Font Awesome 6.4** - Professional icons

### Backend
- **Python 3.x** - Server-side logic
- **Flask** - Lightweight web framework
- **Flask-CORS** - Cross-Origin Resource Sharing support
- **DeepFace** - AI emotion recognition library
- **OpenCV (cv2)** - Image processing and encoding
- **NumPy** - Array processing
- **TensorFlow/Keras** - Deep learning backend

---

## 🧠 How It Works

### 1. **User Initiates Camera**
   - User clicks "Start" button
   - Browser requests camera access
   - Video feed displays in real-time

### 2. **Image Capture & Processing**
   - Every 2 seconds, a frame is captured from the video stream
   - Frame is converted to JPEG format (base64 encoded)
   - Image data sent to Flask backend via POST request

### 3. **Emotion Analysis**
   - DeepFace analyzes the facial features
   - Returns emotion confidence scores:
     - Angry, Disgust, Fear, Happy, Sad, Surprise, Neutral
   - Highest confidence emotion is selected as "dominant emotion"

### 4. **Recommendation Generation**
   - Backend database lookup based on detected emotion
   - Returns 3 curated recommendations in selected category
   - Frontend displays results with emoji and emotion label

### 5. **UI Updates**
   - Emotion name and emoji update
   - Recommendations list refreshes
   - Status message shows success/error
   - Confidence indicator updates

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- Modern web browser with webcam support
- Internet connection (for initial dependencies)

### Setup Steps

1. **Clone/Download the project**
   ```bash
   cd c:\Users\hp5cd\OneDrive\Desktop\Emojifyy
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install flask flask-cors deepface opencv-python numpy tensorflow
   ```

4. **Run the Flask server**
   ```bash
   python app.py
   ```

5. **Open in browser**
   - Navigate to: `http://localhost:5000`
   - You should see the Emojifyy interface

---

## 📖 Usage

### Step-by-Step Guide

1. **Choose Category**
   - Select from dropdown: Songs, Movies, or Series
   - Default is Songs

2. **Start Camera**
   - Click the green "Start" button
   - Grant camera permissions when prompted
   - You should see your live video feed

3. **Make Expressions**
   - Smile, frown, look surprised, etc.
   - The AI analyzes your face every 2 seconds

4. **Get Recommendations**
   - Your detected emotion displays with emoji
   - Recommendations appear in real-time
   - Emotion updates as your expression changes

5. **Stop When Done**
   - Click the red "Stop" button to end the session
   - Camera feed closes and analysis stops

### Tips for Best Results
- Ensure good lighting
- Face the camera directly
- Make clear, distinct expressions
- Keep face in frame center
- Check recommendations update smoothly

---

## 📁 Project Structure

```
Emojifyy/
├── app.py                    # Flask backend application
├── README.md                 # This file
└── templates/
    └── index.html           # Frontend interface & JavaScript
```

### File Descriptions

**app.py** (Python Backend)
- Flask application with routes
- DeepFace emotion analysis
- CORS configuration
- Recommendation database
- Error handling

**index.html** (Frontend & UI)
- Responsive HTML structure
- Professional CSS styling
- Real-time JavaScript logic
- Camera control & WS communication

---

## 😊 Emotion Categories

### How Emotions Map to Recommendations

| Emotion | Emoji | Use Case |
|---------|-------|----------|
| **Happy** | 😊 | Upbeat, feel-good content |
| **Sad** | 😞 | Emotional, touching stories |
| **Angry** | 😠 | Action-packed, intense content |
| **Surprise** | 😲 | Plot-twist, mysterious content |
| **Fear** | 😨 | Thriller, suspenseful content |
| **Disgust** | 🤢 | Dark, edgy content |
| **Neutral** | 😐 | Classic, balanced content |

Each emotion has 3 curated recommendations across:
- **Songs**: Music recommendations
- **Movies**: Film suggestions
- **Series**: TV show recommendations

---

## 🔌 API Endpoints

### POST /analyze
Analyzes facial emotion from image data

**Request:**
```json
{
  "image": "data:image/jpeg;base64,...",
  "category": "Songs"
}
```

**Response:**
```json
{
  "emotion": "happy",
  "emoji": "😊",
  "confidence": 87,
  "recommendations": [
    "Happy - Pharrell Williams",
    "Can't Stop the Feeling! - Justin Timberlake",
    "Shake It Off - Taylor Swift"
  ]
}
```

**Error Response:**
```json
{
  "error": "Analysis failed: [error message]"
}
```

---

## 🎨 UI Features

### Design Highlights
- **Glassmorphism Effect** - Frosted glass-like panels
- **Gradient Backgrounds** - Smooth color transitions
- **Smooth Animations** - Floating emoji, button hover effects
- **Responsive Layout** - Grid-based adaptive design
- **Custom Scrollbar** - Styled scrollbars in recommendation lists
- **Status Indicators** - Pulsing indicators for real-time feedback

### Color Scheme
- **Primary**: Cyan (#00d4ff)
- **Background**: Dark blue (#0f0f23)
- **Accent**: Light cyan (#0099ff)
- **Success**: Green (#4caf50)
- **Error**: Red (#ff4343)

---

## 🐛 Troubleshooting

### Camera Not Working
- Check browser camera permissions
- Try refreshing the page
- Ensure no other app is using the camera

### Processing Slow
- Improve lighting conditions
- Get closer to camera
- Clear browser cache
- Restart Flask server

### "Failed to fetch" Error
- Verify Flask server is running on port 5000
- Check network connection
- Try accessing http://localhost:5000 directly

### No Recommendations
- Ensure you selected a category
- Your emotion may not have recommendations in that category
- Try a different category

---

## 📝 Version History

### v1.0 (Current)
- ✅ Real-time emotion detection
- ✅ Multi-category recommendations
- ✅ Professional UI with animations
- ✅ CORS support
- ✅ Error handling & status feedback

---

## 🏆 Future Enhancements

Potential features for future versions:
- [ ] Emotion history tracking
- [ ] User preferences learning
- [ ] Spotify integration
- [ ] Movie database API integration
- [ ] Social sharing features
- [ ] Mood analytics dashboard
- [ ] Multiple face detection
- [ ] Voice command support

---

## 📄 License

This project is open-source and available for personal and educational use.

---

## 🤝 Contributing

Found a bug or have a feature idea? Feel free to improve the project!

---

## 👨‍💻 Author

**Emojifyy Development Team**
- AI-Powered Emotion Recognition
- Smart Content Recommendations

---

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review error messages in browser console
3. Verify Flask server is running properly
4. Ensure all dependencies are installed

---

## 🌟 Credits

- **DeepFace** - Emotion detection AI model
- **Flask** - Web framework
- **OpenCV** - Image processing
- **Font Awesome** - Icon library

---

**Last Updated:** May 11, 2026  
**Version:** 1.0  
**Status:** Production Ready ✨