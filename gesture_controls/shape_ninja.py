"""
Shape Ninja Game - An interactive gesture-based game.

A game where players use hand gestures to slice falling shapes
and increase their score.
"""

import cv2
import mediapipe as mp
import random
import time
import math

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

# Setup camera
cap = cv2.VideoCapture(0)
width, height = 640, 480
cap.set(3, width)
cap.set(4, height)


class FallingShape:
    """Represents a falling shape in the game."""
    
    def __init__(self):
        """Initialize a new falling shape with random properties."""
        self.x = random.randint(50, width - 50)
        self.y = 0
        self.size = random.randint(30, 50)
        self.speed = random.uniform(3, 7)
        self.color = random.choice([(255, 0, 0), (0, 255, 0), (0, 255, 255)])
        self.shape = random.choice(['circle', 'square'])

    def move(self):
        """Move the shape down by its speed."""
        self.y += self.speed

    def draw(self, frame):
        """Draw the shape on the frame."""
        if self.shape == 'circle':
            cv2.circle(frame, (int(self.x), int(self.y)), self.size, self.color, -1)
        else:
            cv2.rectangle(frame, 
                          (int(self.x - self.size), int(self.y - self.size)),
                          (int(self.x + self.size), int(self.y + self.size)),
                          self.color, -1)

    def is_sliced(self, finger_x, finger_y):
        """Check if the shape has been sliced by the finger."""
        distance = math.hypot(self.x - finger_x, self.y - finger_y)
        return distance < self.size


def run_game():
    """Run the Shape Ninja game."""
    # Game variables
    shapes = []
    score = 0
    spawn_time = time.time()

    while True:
        ret, frame = cap.read()
        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        finger_x, finger_y = -1, -1
        if results.multi_hand_landmarks:
            for hand in results.multi_hand_landmarks:
                lm = hand.landmark
                h, w, _ = frame.shape
                finger_x = int(lm[8].x * w)
                finger_y = int(lm[8].y * h)
                cv2.circle(frame, (finger_x, finger_y), 8, (0, 255, 0), -1)
                mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        # Spawn new shape
        if time.time() - spawn_time > 1:
            shapes.append(FallingShape())
            spawn_time = time.time()

        # Move and draw shapes
        for shape in shapes[:]:
            shape.move()
            shape.draw(frame)
            if finger_x != -1 and shape.is_sliced(finger_x, finger_y):
                shapes.remove(shape)
                score += 1

        # Draw score
        cv2.putText(frame, f"Score: {score}", (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

        cv2.imshow("Shape Ninja", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run_game()
