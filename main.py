import cv2

# Open camera ONCE
cap = cv2.VideoCapture(0)  # use 0 or 1 depending on your camera
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 160)

frame_skip = 1
count = 0


ascii_chars = " .:-=+*#%@"
scale = len(ascii_chars) / 256

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break

        frame = cv2.flip(frame, 1)

        count += 1
        if count % frame_skip != 0:
            continue

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        h, w = gray.shape
        new_w = 320
        new_h = int(h / w * new_w / 2)
        gray_small = cv2.resize(gray, (new_w, new_h))
        indices = (gray_small * scale).astype(int)
        ascii_frame = "\n".join(["".join([ascii_chars[i] for i in row]) for row in indices])
        print("\033[H" + "\033[32m" + ascii_frame + "\033[0m")
except KeyboardInterrupt:
    cap.release()