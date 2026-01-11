# Focuse - Enterprise Gesture Control System

A hand gesture recognition system that allows you to open web links using hand poses and finger counting detected through your webcam.

## Features

- **Hand Detection & Tracking**: Real-time hand detection using MediaPipe
- **Gesture Recognition**: Identifies hand gestures based on finger count (1-5 fingers)
- **Dual-Hand Support**: Supports both left and right hands with distinct gesture mappings
- **Quick Link Access**: Open predefined URLs with simple hand gestures
- **Admin Reset**: Hold up all 10 fingers (both hands showing 5) to reset opened links
- **Security**: System locks when multiple hands are detected to prevent unintended actions
- **Hold-to-Confirm**: Requires holding a gesture for 1 second before opening a link

## System Requirements

- Python 3.7+
- Webcam
- Google Chrome installed at default location (`C:\Program Files\Google\Chrome\Application\chrome.exe`)
- Windows OS

## Installation

1. Clone or download this project
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Dependencies

- **opencv-python** (4.9.0.80): Computer vision library for webcam access and image processing
- **mediapipe** (0.10.9): Hand detection and pose estimation

## Usage

Run the application:

```bash
python Gesture_Control_UI.py
```

### Gesture Mapping

**Left Hand Gestures:**
| Fingers | URL |
|---------|-----|
| 1 | https://www.typingclub.com/ |
| 2 | https://www.youtube.com/ |
| 3 | https://www.wikipedia.org/ |
| 4 | https://www.geeksforgeeks.org |
| 5 | https://www.netflix.com/ |

**Right Hand Gestures:**
| Fingers | URL |
|---------|-----|
| 1 | https://www.google.com/search?q=google+gemini |
| 2 | https://chat.openai.com/guest |
| 3 | https://www.bhaskar.com/ |
| 4 | https://www.instagram.com/ |
| 5 | https://www.linkedin.com/ |

## How to Use

1. Run the application
2. A window titled "Enterprise Gesture Control System" will open showing your webcam feed
3. Show your left or right hand to the camera
4. Hold up the desired number of fingers (1-5) for 1 second
5. The corresponding URL will open in a new Chrome guest window
6. To reset all opened links, hold both hands up with all 10 fingers visible

## Controls

- **Press 'Q'** or close the window to exit the application
- **Hold gesture for 1 second**: Required to trigger link opening
- **Both hands with 5 fingers**: Admin reset (clears opened links history)
- **Multiple hands**: System locks for safety

## Configuration

To modify URLs, edit the `URLS` dictionary in `Focuse.py`:

```python
URLS = {
    "Left_1": "https://your-url.com/",
    "Left_2": "https://another-url.com/",
    # ... etc
}
```

To adjust gesture hold time, modify `HOLD_TIME` (in seconds):

```python
HOLD_TIME = 1.0  # Change this value
```

## Troubleshooting

- **Camera not detected**: Ensure your webcam is connected and not in use by another application
- **Hand detection not working**: Ensure adequate lighting and keep hands within the frame
- **Chrome not opening**: Verify Chrome is installed at the default Windows location
- **System locked on multiple hands**: Show only one hand at a time

## License

This project is provided as-is for educational purposes.
