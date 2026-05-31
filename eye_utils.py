# eye_utils.py

import numpy as np

# Indices for left and right eyes in MediaPipe FaceMesh
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]
LEFT_EAR = 234
RIGHT_EAR = 454

def eye_aspect_ratio(landmarks, eye_indices, w, h):
    points = [(int(landmarks[idx].x * w), int(landmarks[idx].y * h)) for idx in eye_indices]
    A = np.linalg.norm(np.array(points[1]) - np.array(points[5]))
    B = np.linalg.norm(np.array(points[2]) - np.array(points[4]))
    C = np.linalg.norm(np.array(points[0]) - np.array(points[3]))
    ear = (A + B) / (2.0 * C)
    return ear

def get_head_orientation(landmarks, w):
    left_ear_x = landmarks[LEFT_EAR].x * w
    right_ear_x = landmarks[RIGHT_EAR].x * w
    if left_ear_x < w * 0.2:
        return 'left'
    elif right_ear_x > w * 0.8:
        return 'right'
    else:
        return 'center'
