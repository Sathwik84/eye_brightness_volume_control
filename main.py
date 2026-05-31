# main.py
import cv2
import mediapipe as mp
import time
import numpy as np
import pyautogui
from eye_utils import LEFT_EYE, RIGHT_EYE, eye_aspect_ratio, get_head_orientation
from system_control import set_brightness, set_volume

# Initialize MediaPipe models
mp_face_mesh = mp.solutions.face_mesh
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

face_mesh = mp_face_mesh.FaceMesh(max_num_faces=1, refine_landmarks=True)
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

# Constants
EAR_THRESH = 0.22
VOL_STEP = 2
BRIGHTNESS_STEP = 2

# State variables
brightness = 70
volume = 50
gesture_text = "N/A"

def count_fingers(hand_landmarks):
    """Counts the number of fingers held up."""
    tip_ids = [4, 8, 12, 16, 20]
    fingers = []
    
    # Thumb (Checking x-coordinate relative to MCP for horizontal movement)
    # This logic assumes right hand; for general use, it might need refinement
    if hand_landmarks.landmark[tip_ids[0]].x < hand_landmarks.landmark[tip_ids[0]-1].x:
        fingers.append(1)
    else:
        fingers.append(0)
        
    # Other four fingers (Checking y-coordinate relative to PIP joints)
    for id in range(1, 5):
        if hand_landmarks.landmark[tip_ids[id]].y < hand_landmarks.landmark[tip_ids[id]-2].y:
            fingers.append(1)
        else:
            fingers.append(0)
            
    return sum(fingers)

def main():
    global brightness, volume, gesture_text
    
    cap = cv2.VideoCapture(0)
    set_brightness(brightness)
    set_volume(volume)
    
    print("System active. Press 'q' to quit.")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        # Preprocess frame
        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process models
        face_results = face_mesh.process(rgb_frame)
        hand_results = hands.process(rgb_frame)
        
        # 1. Face & Eye Processing (Brightness)
        if face_results.multi_face_landmarks:
            face_landmarks = face_results.multi_face_landmarks[0].landmark
            
            left_ear = eye_aspect_ratio(face_landmarks, LEFT_EYE, w, h)
            right_ear = eye_aspect_ratio(face_landmarks, RIGHT_EYE, w, h)
            
            # Brightness control: Close both eyes to dim
            if left_ear < EAR_THRESH and right_ear < EAR_THRESH:
                brightness = max(0, brightness - BRIGHTNESS_STEP)
                set_brightness(brightness)
                cv2.putText(frame, "EYES CLOSED - DIMMING", (w-250, 30), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            else:
                # Optional: Slowly return to a default or keep as is? 
                # Keeping it as is per smart_controls logic, or slightly increasing if open?
                # The user likely wants it to stay at the set level or increase.
                pass

        # 2. Hand Gesture Processing (Volume & Media)
        gesture_text = "No Gesture"
        if hand_results.multi_hand_landmarks:
            for hand_landmarks in hand_results.multi_hand_landmarks:
                finger_count = count_fingers(hand_landmarks)
                
                # Draw hand landmarks
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                
                # Gesture mapping
                if finger_count == 5:    # Open hand
                    volume = min(100, volume + VOL_STEP)
                    set_volume(volume)
                    gesture_text = "VOLUME UP"
                elif finger_count == 0:  # Fist
                    volume = max(0, volume - VOL_STEP)
                    set_volume(volume)
                    gesture_text = "VOLUME DOWN"
                elif finger_count == 2:  # Peace sign
                    pyautogui.press('playpause')
                    gesture_text = "PLAY/PAUSE"
                    time.sleep(0.3) # Debounce
                elif finger_count == 1: # Index finger
                    # Extra gesture or just ignore
                    gesture_text = "INDEX UP"
                elif finger_count == 3: # Three fingers
                    pyautogui.press('nexttrack')
                    gesture_text = "NEXT TRACK"
                    time.sleep(0.3)
                elif finger_count == 4: # Four fingers
                    pyautogui.press('prevtrack')
                    gesture_text = "PREV TRACK"
                    time.sleep(0.3)

        # 3. Head Orientation (Optional Visual Hint)
        if face_results.multi_face_landmarks:
            orientation = get_head_orientation(face_results.multi_face_landmarks[0].landmark, w)
            if orientation != 'center':
                cv2.putText(frame, f"Head: {orientation.upper()}", (w-200, h-20), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

        # UI Overlay
        # Background for text
        cv2.rectangle(frame, (0, 0), (250, 100), (0, 0, 0), -1)
        cv2.putText(frame, f'Brightness: {brightness}%', (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, f'Volume: {volume}%', (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, f'Gesture: {gesture_text}', (10, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.imshow('Smart Control - Final', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()

