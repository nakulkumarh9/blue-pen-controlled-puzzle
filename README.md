# blue-pen-controlled-puzzle
A Python-based interactive image puzzle using OpenCV and computer vision to detect a blue pen and interact with shuffled image pieces.
# Blue Pen Controlled Image Puzzle

A computer vision-based interactive puzzle game developed using Python and OpenCV. The application uses a webcam to capture an image, divides it into puzzle pieces, shuffles them, and allows users to interact with the puzzle by pointing a blue-coloured pen at the screen.

## Project Overview

This project combines real-time image processing and colour-based object detection to create an interactive puzzle experience.

A webcam captures an image, which is converted into a 3×3 puzzle. The pieces are randomly shuffled, and the user can select and swap pieces by pointing a blue pen at them and pressing the spacebar.

## Key Features

- **Real-Time Webcam Integration:** Captures live video through the computer's camera.
- **Blue Pen Detection:** Detects a blue-coloured pen using HSV colour segmentation.
- **Image Capture:** Captures an image from the webcam.
- **Puzzle Generation:** Automatically divides the captured image into a 3×3 grid.
- **Random Shuffling:** Randomly rearranges the puzzle pieces.
- **Pen Position Tracking:** Tracks the detected blue pen's position on the screen.
- **Interactive Piece Selection:** Uses the pen position and keyboard input to select and swap puzzle pieces.
- **Move Counter:** Tracks the number of moves performed.
- **Time Tracking:** Displays the elapsed time.
- **Win Detection:** Identifies when all puzzle pieces are restored to their original positions.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and image processing |
| NumPy | HSV colour range and image operations |
| Random | Shuffling puzzle pieces |
| Time | Tracking elapsed time |

## Project Requirements

- Python 3.x
- Working webcam
- Blue-coloured pen
- Windows, Linux or macOS

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nakulkumarh9/blue-pen-controlled-puzzle.git
```

### 2. Navigate to the Project Folder

```bash
cd blue-pen-controlled-puzzle
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python puzzle.py
```

## How to Play

1. Connect your webcam and run the Python application.
2. Position an image inside the green capture box displayed on the screen.
3. Press **S** to capture the image.
4. Press **1** to generate and start the shuffled puzzle.
5. Point a blue-coloured pen at the puzzle pieces.
6. Press **SPACE** to select a piece.
7. Point the pen at another piece and press **SPACE** again to swap the selected pieces.
8. Continue until the original image is restored.
9. Press **ESC** to exit the application.

## Controls

| Key | Action |
|---|---|
| S | Capture image |
| 1 | Start puzzle |
| SPACE | Select or swap puzzle pieces |
| ESC | Exit application |

## Project Structure

```text
blue-pen-controlled-puzzle/
│
├── puzzle.py
├── requirements.txt
├── README.md
└── screenshots/
```

## Computer Vision Approach

The application uses HSV (Hue, Saturation, Value) colour space to identify the blue pen.

The detection process involves:

1. Capturing a frame from the webcam.
2. Converting the frame from BGR to HSV colour space.
3. Applying a predefined HSV threshold for blue.
4. Generating a binary mask using colour segmentation.
5. Detecting contours in the mask.
6. Identifying the largest suitable contour.
7. Calculating the pen's approximate position using a minimum enclosing circle.

The detected coordinates are then used to identify the puzzle piece being pointed at.

## Future Enhancements

- Multiple puzzle difficulty levels.
- Support for different grid sizes.
- Improved pen interaction without keyboard input.
- Graphical user interface.
- Scoreboard and leaderboard.
- Support for additional object colours.

## Author

**Nakul Kumar H.**

GitHub: [@nakulkumarh9](https://github.com/nakulkumarh9)

---

*Developed as a Python, OpenCV and Computer Vision project.*
