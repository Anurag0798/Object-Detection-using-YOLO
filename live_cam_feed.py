import cv2
from ultralytics import YOLO
import winsound

def main():
    cap = cv2.VideoCapture(1)
    
    model = YOLO("yolov8n.pt")
    
    while True:
        ret, frame = cap.read()
        
        result = model.predict(source = frame, show = False, conf = .5)
        results = result[0]
        detected_frame = results.plot()
        classes = results.boxes.cls.cpu().numpy().astype(int)
        
        if 0 in classes:
            print("Person Detected")
            cv2.imwrite("person.jpg", frame)
            winsound.Beep(1000, 500)
            
        cv2.imshow("Live object detection from my web cam feed", detected_frame)
        
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
        
    cap.release()
    cv2.destroyAllWindows()
    
if __name__ == "__main__":
    main()