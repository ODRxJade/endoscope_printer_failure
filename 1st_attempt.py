import cv2
import os 
from datetime import datetime


#Initializing paths,directories and formats

save_dir="/home/jaden/endoscope_project/captured_frames"
capture_url='http://jaden:8080/?action=stream'
frames_save=30
frame_count=0
file_type=".jpg"

video_stream=cv2.VideoCapture(capture_url)




while True:
    ret,frames=video_stream.read()     #Splits the video capture footage into ret and frames where ret is binary for whether the footage is being captured.

    if not ret:          
        print("Error. No frames captured")
        break 
    if frame_count % frames_save ==0:
        timestamp=datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        filename = f"frame_{timestamp}{file_type}"
        cv2.imwrite(os.path.join(save_dir, filename), frames)
        print(f"[INFO] Saved: {filename}")

    cv2.imshow("Live Feed (press q to quit)", frames)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_stream.release()
cv2.destroyAllWindows()