import cv2
import mediapipe as mp
import math

# 1. Setup MediaPipe Hands
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

# Create hand detector
hands = mp_hands.Hands(static_image_mode=False,
                       max_num_hands=1,
                       min_detection_confidence=0.5,
                       min_tracking_confidence=0.5)

# 2. Start Webcam
cap = cv2.VideoCapture(0)

# -------- Helper Functions --------

# Compute Euclidean distance between two landmarks
def distance(point1, point2):
    return math.hypot(point1.x - point2.x, point1.y - point2.y)

# Detect if all fingers are folded (fist)
def is_fist(landmarks):
    folded = 0
    for tip_id, base_id in [(8, 6), (12, 10), (16, 14), (20, 18)]:
        if landmarks[tip_id].y > landmarks[base_id].y:
            folded += 1
    return folded == 4

# Detect if all fingers are extended
def is_open_palm(landmarks):
    extended = 0
    for tip_id, base_id in [(8, 6), (12, 10), (16, 14), (20, 18)]:
        if landmarks[tip_id].y < landmarks[base_id].y:
            extended += 1
    return extended == 4

def is_pointing(landmarks):
    return (landmarks[8].y < landmarks[6].y and  # index up
            landmarks[12].y > landmarks[10].y and
            landmarks[16].y > landmarks[14].y and
            landmarks[20].y > landmarks[18].y)

def peace_sign(landmarks):
    return (landmarks[8].y < landmarks[6].y and  # index up
            landmarks[12].y < landmarks[10].y and
            landmarks[16].y > landmarks[14].y and
            landmarks[20].y > landmarks[18].y)

def is_rocking(landmarks):
    return (landmarks[8].y < landmarks[6].y and  # index up
            landmarks[12].y > landmarks[10].y and
            landmarks[16].y > landmarks[14].y and
            landmarks[20].y < landmarks[18].y)   # pinky up

def blaxk_intro(landmarks):
    return (landmarks[8].y > landmarks[6].y and  
            landmarks[12].y > landmarks[10].y and
            landmarks[16].y > landmarks[14].y and
            landmarks[20].y < landmarks[18].y)   # pinky up

def call_blaxk(landmarks):
    return (landmarks[4].y < landmarks[3].y and  # thumb up
            landmarks[8].y > landmarks[6].y and  
            landmarks[12].y > landmarks[10].y and
            landmarks[16].y > landmarks[14].y and
            landmarks[20].x < landmarks[18].x)   # pinky up

def thumbs_up(landmarks):
    return (
        landmarks[4].y < landmarks[2].y and   # thumb is pointing up
        landmarks[8].y > landmarks[6].y and   # index finger folded
        landmarks[12].y > landmarks[10].y and # middle finger folded
        landmarks[16].y > landmarks[14].y and # ring finger folded
        landmarks[20].y > landmarks[18].y     # pinky folded
    )

# Decide which gesture is detected
def detect_gesture(landmarks):
    if is_fist(landmarks):
        return "Fist"
    elif peace_sign(landmarks):
        return "Peace"
    elif is_open_palm(landmarks):
        return "Palm"
    elif is_pointing(landmarks):
        return "Mechatronics Level 1 Student"
    elif thumbs_up(landmarks):
        return "Thumbs Up"
    elif is_rocking(landmarks):
        return "Rock"
    elif blaxk_intro(landmarks):
        return "Hi there I am Blaxk"
    elif call_blaxk(landmarks):
        return "Call Blaxk"
    else:
        return "Unknown"

# -------- Main Loop --------

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Flip for natural feel and convert to RGB
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process with MediaPipe
    result = hands.process(rgb_frame)

    gesture = "No Hand Detected"

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            # Draw hand skeleton
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Detect gesture
            gesture = detect_gesture(hand_landmarks.landmark)

    # Display gesture on screen
    cv2.putText(frame, f"Gesture: {gesture}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Show the frame
    cv2.imshow("Hand Gesture Recognition", frame)

    # Break on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
