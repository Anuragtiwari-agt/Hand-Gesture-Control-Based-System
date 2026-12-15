import cv2 
import mediapipe as mp
import pyautogui
import time

# Function to count the number of fingers extended
def count_fingers(lst):
    cnt = 0

    # Calculate threshold for finger detection
    thresh = (lst.landmark[0].y * 100 - lst.landmark[9].y * 100) / 2

    # Check if fingers are extended based on landmarks
    if (lst.landmark[5].y * 100 - lst.landmark[8].y * 100) > thresh:
        cnt += 1

    if (lst.landmark[9].y * 100 - lst.landmark[12].y * 100) > thresh:
        cnt += 1

    if (lst.landmark[13].y * 100 - lst.landmark[16].y * 100) > thresh:
        cnt += 1

    if (lst.landmark[17].y * 100 - lst.landmark[20].y * 100) > thresh:
        cnt += 1

    if (lst.landmark[5].x * 100 - lst.landmark[4].x * 100) > 6:
        cnt += 1

    return cnt 

# Step 1: Initialize video capture from camera
cap = cv2.VideoCapture(0)

# Step 2: Initialize MediaPipe hands module
drawing = mp.solutions.drawing_utils
hands = mp.solutions.hands
hand_obj = hands.Hands(max_num_hands=1)

start_init = False 
prev = -1

# Step 3: Main loop for hand gesture detection and control
while True:
    # Step 4: Record current time
    end_time = time.time()
    
    # Step 5: Read frame from camera and flip it horizontally
    _, frm = cap.read()
    frm = cv2.flip(frm, 1)

    # Step 6: Process the frame to detect hand landmarks
    res = hand_obj.process(cv2.cvtColor(frm, cv2.COLOR_BGR2RGB))

    # Step 7: If hand landmarks are detected
    if res.multi_hand_landmarks:
        # Step 8: Get hand landmarks
        hand_keyPoints = res.multi_hand_landmarks[0]
        
        # Step 9: Count the number of fingers extended
        cnt = count_fingers(hand_keyPoints)

        # Step 10: Perform action based on detected gesture
        if not(prev == cnt):
            if not(start_init):
                start_time = time.time()
                start_init = True
            elif (end_time - start_time) > 0.002:
                if (cnt == 1):
                    pyautogui.press("right")
                elif (cnt == 2):
                    pyautogui.press("left")
                elif (cnt == 3):
                    pyautogui.press("up")
                elif (cnt == 4):
                    pyautogui.press("down")
                elif (cnt == 5):
                    pyautogui.press("space")

                prev = cnt
                start_init = False

        # Step 11: Draw hand landmarks on the frame
        drawing.draw_landmarks(frm, hand_keyPoints, hands.HAND_CONNECTIONS)

    # Step 12: Display the frame with hand landmarks
    cv2.imshow("window", frm)

    # Step 13: Break the loop if 'Esc' key is pressed
    if cv2.waitKey(1) == 27:
        cv2.destroyAllWindows()
        cap.release()
        break
