# Gesture Controls

A Python package for hand gesture recognition and interactive gesture-based games using MediaPipe and OpenCV.

## Features

- **Gesture Recognition**: Detects various hand gestures including:
  - Fist
  - Peace sign
  - Open palm
  - Pointing
  - Thumbs up
  - Rock gesture
  - Custom gestures
  
- **Shape Ninja Game**: An interactive game where players use hand gestures to slice falling shapes in real-time

## Requirements

- Python 3.7+
- OpenCV (cv2)
- MediaPipe
- NumPy

## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/gesture_controls.git
cd gesture_controls
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install opencv-python mediapipe numpy
```

## Usage

### Gesture Recognition

Run the gesture recognition module:

```bash
python gesture_controls/gesture.py
```

This will start a webcam feed that detects and displays recognized hand gestures in real-time.

### Shape Ninja Game

Play the interactive game:

```bash
python gesture_controls/gestureGame.py
```

Use your hand gestures to slice falling shapes and increase your score!

**Controls:**
- **Index finger up**: Pointing/slicing gesture
- **q key**: Quit the game

## How It Works

### Gesture Detection

The gesture recognition system uses MediaPipe's hand tracking to detect 21 hand landmarks. These landmarks are analyzed to determine which gesture is being performed by comparing finger positions relative to each other.

### Shape Ninja Game

The game spawns randomly colored shapes (circles and squares) that fall from the top of the screen. Your index finger position is tracked, and whenever it collides with a shape, the shape disappears and your score increases.

## Gesture List

| Gesture | Detection |
|---------|-----------|
| Fist | All fingers folded |
| Peace | Index and middle fingers extended, others folded |
| Palm | All fingers extended |
| Pointing | Index finger extended, others folded |
| Thumbs Up | Thumb pointing up, all fingers folded |
| Rock | Index and pinky extended, others folded |

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Created by Blaxk

## Acknowledgments

- [MediaPipe](https://mediapipe.dev/) - For hand detection and tracking
- [OpenCV](https://opencv.org/) - For computer vision processing
