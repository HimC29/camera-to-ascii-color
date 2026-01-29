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

        count += 1
        if count % frame_skip != 0:
            continue

        frame = cv2.flip(frame, 1)

        h, w, _ = frame.shape
        new_w = 320
        new_h = int(h / w * new_w / 2)
        frame_small = cv2.resize(frame, (new_w, new_h))

        rows = []
        for row in frame_small:
            line = ""
            for b, g, r in row:
                line += f"\033[38;2;{r};{g};{b}m█\033[0m"
            rows.append(line)
    
        ascii_frame = "\n".join(rows)
        print("\033[2J\033[H" + ascii_frame)
except KeyboardInterrupt:
    cap.release()
    cv2.destroyAllWindows()