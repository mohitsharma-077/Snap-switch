import cv2
import mediapipe as mp
import subprocess
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
fingers_close = False
was_close = False
previous_distance = 0
snap_cooldown = 0
mp_draw= mp.solutions.drawing_utils
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:
    success, frame = camera.read()
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)
    if results.multi_hand_landmarks:
     for hand in results.multi_hand_landmarks:
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
        thumb = hand.landmark[4]
        index = hand.landmark[8]
        middle = hand.landmark[12]
        distance = ((thumb.x - middle.x)**2 + (thumb.y - middle.y)**2) ** 0.5
        change = distance - previous_distance
        print("CLOSE:", fingers_close, "CHANGE:", change)
        fingers_close = distance < 0.05
        print("was:", was_close, "now:", fingers_close, "change:", change)
        if was_close and not fingers_close and change > 0.04 :
            print("SNAP!")
            camera.release()
            subprocess.run(["rundll32.exe","powrprof.dll,SetSuspendState", "0", "1", "0"])
        was_close = fingers_close
        previous_distance = distance
    

    if success:
        cv2.imshow("SnapSleep Camera", frame)

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
