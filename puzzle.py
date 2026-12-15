import cv2
import numpy as np
import random
import time

WIDTH = 1280
HEIGHT = 720

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not found")
    quit()

LOWER_BLUE = np.array([100,120,50])
UPPER_BLUE = np.array([140,255,255])

STATE_CAPTURE = 0
STATE_MENU = 1
STATE_PUZZLE = 2
STATE_WIN = 3

state = STATE_CAPTURE

captured_image = None

grid_size = 3

pieces = []

selected_piece = None

moves = 0

start_time = None


def detect_pen(frame):

    hsv = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2HSV
    )

    mask = cv2.inRange(
        hsv,
        LOWER_BLUE,
        UPPER_BLUE
    )

    contours,_ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if len(contours)==0:
        return None

    c = max(
        contours,
        key=cv2.contourArea
    )

    if cv2.contourArea(c) < 400:
        return None

    (x,y),r = cv2.minEnclosingCircle(c)

    return (int(x),int(y))


def capture_center(frame):

    size = 360

    x = WIDTH//2-size//2
    y = HEIGHT//2-size//2

    return frame[
        y:y+size,
        x:x+size
    ].copy()


def generate_puzzle(img,n):

    global pieces

    pieces = []

    h,w = img.shape[:2]

    ph = h//n
    pw = w//n

    idx = 0

    for r in range(n):

        for c in range(n):

            piece = img[
                r*ph:(r+1)*ph,
                c*pw:(c+1)*pw
            ]

            pieces.append({
                "img":piece,
                "correct":idx
            })

            idx += 1

    random.shuffle(pieces)

def draw_menu(frame):

    cv2.putText(
        frame,
        "3x3 PUZZLE",
        (450,180),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        (0,255,255),
        4
    )

    cv2.putText(
        frame,
        "Press 1 To Start",
        (430,320),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,255,255),
        2
    )


def draw_stats(frame):

    elapsed = 0

    if start_time is not None:
        elapsed = int(
            time.time()-start_time
        )

    cv2.putText(
        frame,
        f"Moves: {moves}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

    cv2.putText(
        frame,
        f"Time: {elapsed}s",
        (20,90),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )


def draw_puzzle(frame):

    board_size = 600

    start_x = 340
    start_y = 60

    cell = board_size // grid_size

    idx = 0

    for r in range(grid_size):

        for c in range(grid_size):

            x = start_x + c*cell
            y = start_y + r*cell

            piece = cv2.resize(
                pieces[idx]["img"],
                (cell,cell)
            )

            frame[
                y:y+cell,
                x:x+cell
            ] = piece

            cv2.rectangle(
                frame,
                (x,y),
                (x+cell,y+cell),
                (255,255,255),
                2
            )

            idx += 1


def piece_under_pen(pos):

    if pos is None:
        return None

    board_size = 600

    start_x = 340
    start_y = 60

    cell = board_size // grid_size

    px,py = pos

    if px < start_x:
        return None

    if py < start_y:
        return None

    if px > start_x+board_size:
        return None

    if py > start_y+board_size:
        return None

    col = (px-start_x)//cell
    row = (py-start_y)//cell

    idx = row*grid_size+col

    if idx >= len(pieces):
        return None

    return int(idx)


def swap_piece(index):

    global selected_piece
    global moves

    if index is None:
        return

    if selected_piece is None:

        selected_piece = index

    else:

        pieces[selected_piece], pieces[index] = \
        pieces[index], pieces[selected_piece]

        selected_piece = None

        moves += 1


def check_win():

    for i in range(len(pieces)):

        if pieces[i]["correct"] != i:
            return False

    return True


def draw_win(frame):

    cv2.putText(
        frame,
        "PUZZLE SOLVED!",
        (280,320),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        (0,255,255),
        4
    )

    cv2.putText(
        frame,
        "Press ESC To Exit",
        (420,420),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,255,255),
        2
    )

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame,1)
    frame = cv2.resize(
        frame,
        (WIDTH,HEIGHT)
    )

    pen = detect_pen(frame)

    if pen is not None:

        cv2.circle(
            frame,
            pen,
            12,
            (0,255,255),
            -1
        )

    if state == STATE_CAPTURE:

        size = 360

        x = WIDTH//2-size//2
        y = HEIGHT//2-size//2

        cv2.rectangle(
            frame,
            (x,y),
            (x+size,y+size),
            (0,255,0),
            2
        )

        cv2.putText(
            frame,
            "Press S To Capture",
            (420,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )

    elif state == STATE_MENU:

        draw_menu(frame)

    elif state == STATE_PUZZLE:

        draw_puzzle(frame)

        draw_stats(frame)

        idx = piece_under_pen(pen)

        if idx is not None:

            cv2.putText(
                frame,
                f"Piece {idx}",
                (20,150),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,255),
                2
            )

        if check_win():
            state = STATE_WIN

    elif state == STATE_WIN:

        draw_puzzle(frame)

        draw_stats(frame)

        draw_win(frame)

    cv2.imshow(
        "Blue Pen Puzzle",
        frame
    )

    key = cv2.waitKey(1) & 0xFF

    if key == 27:
        break

    if state == STATE_CAPTURE:

        if key == ord('s'):

            captured_image = capture_center(
                frame
            )

            state = STATE_MENU

    elif state == STATE_MENU:

        if key == ord('1'):

            generate_puzzle(
                captured_image,
                3
            )

            start_time = time.time()

            state = STATE_PUZZLE

    elif state == STATE_PUZZLE:

        if key == 32:

            swap_piece(
                piece_under_pen(
                    pen
                )
            )

cap.release()
cv2.destroyAllWindows()

