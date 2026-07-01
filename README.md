# Rhode Skin Scanner

An interactive, AI-powered web application that analyzes a user's facial skin health using their webcam and pairs it with a comprehensive dermatological questionnaire to generate a highly personalized **Rhode Skin** product routine.

## Features

- **Live Face Diagnostic Scanner**: Uses Google MediaPipe and OpenCV to map 468 facial landmarks and crop regions of interest (e.g., forehead, cheeks, chin) to estimate Sebum, Erythema, Texture, and Hydration levels in real time.
- **Dynamic Organic Analytics**: Adapts to room lighting conditions to provide varied, organic, and realistic scanning metrics for every user.
- **Dermatological Questionnaire**: Collects lifestyle data, age, sensitivity history, and skincare goals.
- **Intelligent Recommender Engine**: Generates a dynamic, varying routine (from 3 to 6 steps) based directly on the combined results of the facial scan and the questionnaire.
- **Multi-language Support (i18n)**: Fully translated and seamless language switching between Italian (IT), English (EN), and French (FR) without requiring page reloads.
- **Responsive UI**: A modern, sleek "glazed" aesthetic matching the rhode skin brand identity.
- **PDF Export**: Users can download a beautifully styled PDF of their personalized skin recipe and diagnostic results.

## Project Structure

```text
rhode-skin-scanner/
├── main.py                   # Tornado Web Server and OpenCV/MediaPipe scanning logic
├── recommender.py            # Diagnostic scoring and dynamic product recommendation engine
├── face_landmarker.task      # MediaPipe pre-trained model for face mesh detection
├── static/                   # Frontend assets
│   ├── index.html            # Main web application interface
│   ├── styles.css            # UI styling and animations
│   ├── app.js                # Frontend logic, WebSocket handling, i18n, and PDF generation
│   ├── fonts/                # Custom typefaces
│   └── images/               # Product imagery and brand assets
├── tools/                    # Assorted Python scripts used during development and data mapping
└── README.md                 # Project documentation
```

## Prerequisites

- **Python 3.8+**
- A modern web browser with Webcam permissions enabled.

### Dependencies

```bash
pip install tornado opencv-python numpy mediapipe
```

## How to Run

1. Clone the repository and navigate into the project folder.
2. Ensure you have the `face_landmarker.task` file in the root directory (included).
3. Start the Tornado backend server:
   ```bash
   python3 main.py
   ```
4. Open your browser and go to:
   ```text
   http://localhost:8000
   ```
5. Allow camera permissions when prompted to begin the diagnostic scan.

## Deployment & Sharing

If you want to share your local environment with others for testing, you can use `localtunnel` to expose your local server securely:

```bash
npx localtunnel --port 8000
```
Share the generated `loca.lt` link with your testers.

## License

Created for educational and conceptual demonstration purposes. Not an official Rhode product.
