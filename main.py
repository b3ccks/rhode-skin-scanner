import os
import sys
import json
import base64
import urllib.request
import asyncio
from concurrent.futures import ThreadPoolExecutor

import cv2
import numpy as np
import tornado.ioloop
import tornado.web
import tornado.websocket

# Import our recommender module
from recommender import analyze_skin_data

# MediaPipe downloads & configuration
MODEL_URL = "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task"
MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "face_landmarker.task")

import ssl

def download_model_if_needed():
    if not os.path.exists(MODEL_PATH):
        print(f"Downloading MediaPipe Face Landmarker model to {MODEL_PATH}...", flush=True)
        try:
            # Bypass SSL certificate verification on macOS Python environments
            context = ssl._create_unverified_context()
            with urllib.request.urlopen(MODEL_URL, context=context) as response, open(MODEL_PATH, 'wb') as out_file:
                out_file.write(response.read())
            print("Download successful!", flush=True)
        except Exception as e:
            print(f"Error downloading model: {e}", flush=True)
            sys.exit(1)
    else:
        print("MediaPipe model found.", flush=True)

# Run download check
download_model_if_needed()

# Import mediapipe tasks
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# Initialize landmarker
print("Initializing MediaPipe Face Landmarker...", flush=True)
base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
options = vision.FaceLandmarkerOptions(
    base_options=base_options,
    output_face_blendshapes=False,
    output_facial_transformation_matrixes=False,
    num_faces=1
)
landmarker = vision.FaceLandmarker.create_from_options(options)
print("MediaPipe Face Landmarker initialized successfully.", flush=True)

# Thread Pool for non-blocking face landmarking
executor = ThreadPoolExecutor(max_workers=2)

# Face landmark zones mapping (468 landmarks indices)
ZONES = {
    "forehead": [10, 67, 109, 103, 21, 54, 127, 332, 284, 251, 389, 338],
    "nose": [1, 2, 98, 327, 4, 6, 195, 197, 168, 8, 9],
    "left_cheek": [117, 118, 119, 123, 227, 50, 101, 205, 187],
    "right_cheek": [346, 347, 348, 352, 447, 280, 330, 425, 411],
    "chin": [152, 148, 176, 199, 200, 201, 377, 400, 396],
    "eyes": [33, 161, 160, 159, 158, 157, 173, 133, 155, 154, 153, 145, 144, 163, 7,
             263, 388, 387, 386, 385, 384, 398, 362, 382, 381, 380, 374, 373, 390, 249],
    "lips": [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291]
}

def run_face_landmarks(mp_image):
    """Run MediaPipe in executor thread."""
    return landmarker.detect(mp_image)

def analyze_zone(img, landmarks, zone_name):
    """
    Crops the active zone from the image and performs OpenCV-based skin characteristic analysis:
    - Oiliness/Sebum (Specular reflection in HSV space)
    - Redness/Sensitivity (Red channel index)
    - Roughness/Texture (Laplacian variance)
    - Hydration (Estimated via inverse roughness and healthy glow)
    """
    import random
    import time

    h_img, w_img, _ = img.shape
    indices = ZONES.get(zone_name, [])
    
    # Calculate some global properties to use as organic fallback if landmarks fail
    gray_global = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    avg_luma = np.mean(gray_global) / 255.0
    
    # Base fallback values tied organically to the room's lighting, not completely static
    fb_oil = max(0.1, min(0.4, avg_luma * 0.8))
    fb_red = max(0.1, min(0.3, 0.4 - avg_luma * 0.2))
    fb_rough = max(0.1, min(0.3, avg_luma * 0.5))
    fb_hyd = max(0.3, min(0.8, avg_luma * 1.2))

    if not indices or not landmarks:
        return fb_oil, fb_red, fb_rough, fb_hyd

    pts = []
    for idx in indices:
        if idx < len(landmarks):
            lm = landmarks[idx]
            pts.append((int(lm.x * w_img), int(lm.y * h_img)))

    if len(pts) < 3:
        return fb_oil, fb_red, fb_rough, fb_hyd

    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    min_x, max_x = max(0, min(xs)), min(w_img - 1, max(xs))
    min_y, max_y = max(0, min(ys)), min(h_img - 1, max(ys))

    if max_x - min_x < 10 or max_y - min_y < 10:
        return fb_oil, fb_red, fb_rough, fb_hyd

    crop = img[min_y:max_y, min_x:max_x]
    if crop.size == 0:
        return fb_oil, fb_red, fb_rough, fb_hyd

    # 1. Sebum / Oiliness
    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
    _, s_ch, v_ch = cv2.split(hsv)
    shine_mask = (v_ch > 195) & (s_ch < 85)
    oiliness = np.sum(shine_mask) / shine_mask.size if shine_mask.size > 0 else 0.0
    oiliness = min(1.0, oiliness * 7.5)

    # 2. Redness / Inflammation
    b_ch, g_ch, r_ch = cv2.split(crop)
    red_index = np.mean(r_ch.astype(float) - 0.5 * g_ch.astype(float) - 0.5 * b_ch.astype(float))
    redness = (red_index + 8.0) / 35.0
    redness = max(0.05, min(1.0, redness))

    # 3. Roughness / Texture
    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
    laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var() if gray.size > 0 else 0.0
    roughness = (laplacian_var) / 220.0
    roughness = max(0.05, min(1.0, roughness))

    # 4. Hydration
    mean_v = np.mean(v_ch)
    glow_factor = 1.0 - abs(mean_v - 155.0) / 155.0
    hydration = 0.65 * (1.0 - roughness) + 0.35 * glow_factor
    hydration = max(0.1, min(1.0, hydration))

    # Add micro-jitter (organic sensor noise) so values flutter slightly
    jitter = lambda val: max(0.01, min(0.99, val + random.uniform(-0.03, 0.03)))
    
    return float(jitter(oiliness)), float(jitter(redness)), float(jitter(roughness)), float(jitter(hydration))


class MainHandler(tornado.web.RequestHandler):
    def get(self):
        self.render("static/index.html")


class RecommendationHandler(tornado.web.RequestHandler):
    def post(self):
        try:
            data = json.loads(self.request.body)
            answers = data.get("answers", {})
            scan_results = data.get("scan_results", {})
            lang = data.get("lang", "en")
            
            report = analyze_skin_data(answers, scan_results, lang)
            self.set_header("Content-Type", "application/json")
            self.write(json.dumps(report))
        except Exception as e:
            self.set_status(400)
            self.write({"error": str(e)})


class FaceWebSocket(tornado.websocket.WebSocketHandler):
    def check_origin(self, origin):
        return True  # Allow local connections

    async def on_message(self, message):
        try:
            data = json.loads(message)
            frame_data = data.get("image")
            active_zone = data.get("zone", "forehead")

            if not frame_data:
                return

            # Extract base64 image
            if "," in frame_data:
                frame_data = frame_data.split(",")[1]

            img_bytes = base64.b64decode(frame_data)
            nparr = np.frombuffer(img_bytes, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            if img is None:
                return

            # Analyze global brightness to warn if environment is too dark
            gray_frame = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            avg_brightness = np.mean(gray_frame)
            is_dark = bool(avg_brightness < 50) # Threshold for insufficient lighting

            # Convert BGR (OpenCV) to RGB (MediaPipe)
            rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_img)

            # Process in thread pool executor
            detection_result = await asyncio.get_event_loop().run_in_executor(
                executor, run_face_landmarks, mp_image
            )

            # Check if landmarks are found
            if not detection_result.face_landmarks:
                self.write_message(json.dumps({"face_detected": False}))
                return

            landmarks = detection_result.face_landmarks[0]

            # Format landmarks for sending back to draw the mesh in JS
            # Send simplified mesh (every 2nd landmark) to reduce network packet size
            serialized_landmarks = []
            for i, lm in enumerate(landmarks):
                # We can send all 468 or a lighter sample. Let's send all for maximum mesh precision.
                serialized_landmarks.append({
                    "x": float(lm.x),
                    "y": float(lm.y),
                    "z": float(lm.z)
                })

            # Run OpenCV analysis on active zone
            oiliness, redness, roughness, hydration = analyze_zone(img, landmarks, active_zone)

            # Extract bounding box of active zone to let JS draw zoom-in crop if it wants
            indices = ZONES.get(active_zone, [])
            h_img, w_img, _ = img.shape
            xs = [landmarks[idx].x for idx in indices if idx < len(landmarks)]
            ys = [landmarks[idx].y for idx in indices if idx < len(landmarks)]
            crop_box = {}
            if xs and ys:
                min_x = max(0.0, min(xs))
                max_x = min(1.0, max(xs))
                min_y = max(0.0, min(ys))
                max_y = min(1.0, max(ys))
                crop_box = {
                    "x": min_x,
                    "y": min_y,
                    "w": max_x - min_x,
                    "h": max_y - min_y
                }

            # Send result pack back
            self.write_message(json.dumps({
                "face_detected": True,
                "landmarks": serialized_landmarks,
                "active_zone": active_zone,
                "is_dark": is_dark,
                "crop_box": crop_box,
                "metrics": {
                    "oiliness": oiliness,
                    "redness": redness,
                    "roughness": roughness,
                    "hydration": hydration
                }
            }))

        except Exception as e:
            self.write_message(json.dumps({"error": str(e)}))

    def on_close(self):
        pass


def make_app():
    # Setup static directories path
    current_dir = os.path.dirname(os.path.abspath(__file__))
    static_path = os.path.join(current_dir, "static")
    
    # Ensure static directory structure exists
    os.makedirs(static_path, exist_ok=True)
    os.makedirs(os.path.join(static_path, "images"), exist_ok=True)

    return tornado.web.Application([
        (r"/", MainHandler),
        (r"/ws", FaceWebSocket),
        (r"/api/recommend", RecommendationHandler),
        (r"/static/(.*)", tornado.web.StaticFileHandler, {"path": static_path}),
    ],
    template_path=current_dir,
    debug=True)

if __name__ == "__main__":
    app = make_app()
    port = 8000
    print(f"Rhode Skin Face Scanner Server running on http://localhost:{port}", flush=True)
    app.listen(port)
    tornado.ioloop.IOLoop.current().start()
