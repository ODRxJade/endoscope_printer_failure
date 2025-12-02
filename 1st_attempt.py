from inference import get_model
import supervision as sv
import cv2
import os 

# Suppress warnings (optional)
os.environ["PALIGEMMA_ENABLED"] = "False"
os.environ["FLORENCE2_ENABLED"] = "False"
os.environ["QWEN_2_5_ENABLED"] = "False"

# Load model ONCE before the loop

model = get_model(
    model_id="endoscope-ai-camera-detection/2",
    api_key="zoHC8kvMJiJJnxxuHDlE"
)
print("Model loaded")

# Create annotators once
bounding_box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()


cap = cv2.VideoCapture(4)

if not cap.isOpened():
    print("Error: Could not open camera")
    exit()

print("Press 'q' to quit")

while True:
    ret, frame = cap.read()
    
    if not ret:
        print("No camera stream detected")
        break
    
    # Run inference
    results = model.infer(frame)[0]
    
    # Get detections
    
    detections = sv.Detections.from_inference(results)
    # mask=detections.data["Classes"]!= "underextrosion"
    
    # Annotate frame
    annotated_frame = bounding_box_annotator.annotate(
        scene=frame, detections=detections)
    annotated_frame = label_annotator.annotate(
        scene=annotated_frame, detections=detections)
    

    cv2.imshow('Defected print', annotated_frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()