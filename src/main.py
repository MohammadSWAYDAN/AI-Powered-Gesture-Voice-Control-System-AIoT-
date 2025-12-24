import cv2
import time
from hand_detector import HandDetector
from voice_recognizer import VoiceRecognizer
from device_controller import DeviceController

def main():
    # --- Initialization Phase ---
    # Load AI Models
    print("[System] Loading Computer Vision Models...")
    hand_detector = HandDetector(min_detection_confidence=0.7) # Matches original prototype
    
    print("[System] Initializing NLP Pipeline...")
    voice_recognizer = VoiceRecognizer()
    
    # Connect Hardware Interface
    device_controller = DeviceController(port='COM5') 

    # Camera Input Stream
    cap = cv2.VideoCapture(0)
    
    # Temporal Smoothing & State Logic
    pinky_raised_time = 0
    pinky_voice_activated = False
    
    previous_states = {'thumb': None, 'index': None, 'middle': None, 'ring': None}
    state_times = {'thumb': 0, 'index': 0, 'middle': 0, 'ring': 0}

    print("[System] AI Inference Loop Started.")
    print("Commands: 'q' to quit.")

    try:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret: break

            # 1. Image Preprocessing
            frame = cv2.flip(frame, 1)
            
            # 2. CV Inference (Hand Landmarks)
            results = hand_detector.process_frame(frame)

            # 3. Post-Processing & Heuristics
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    hand_detector.draw_landmarks(frame, hand_landmarks)
                    landmarks = hand_landmarks.landmark

                    # Spatial Mapping (Landmark -> Boolean State)
                    fingers = {
                        'thumb': hand_detector.is_thumb_raised(landmarks),
                        'index': hand_detector.is_index_raised(landmarks),
                        'middle': hand_detector.is_middle_raised(landmarks),
                        'ring': hand_detector.is_ring_raised(landmarks),
                        'pinky': hand_detector.is_pinky_raised(landmarks)
                    }

                    # HUD: Inference Status
                    cv2.putText(frame, "AI INFERENCE: ACTIVE", (10, 30), 
                              cv2.FONT_HERSHEY_PLAIN, 1.5, (0, 255, 0), 2)

                    y_pos = 70
                    for name, state in fingers.items():
                        color = (0, 255, 0) if state else (0, 0, 255)
                        status_text = f"{name.upper()}: {1 if state else 0}" # Binary representation
                        cv2.putText(frame, status_text, (10, y_pos), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
                        y_pos += 30

                    # 4. Command Logic (Temporal Filtering)
                    current_time = time.time()
                    gesture_map = [
                        ('thumb', 'TURN_ON_LED', 'TURN_OFF_LED'),
                        ('index', 'TURN_ON_SERVO', 'TURN_OFF_SERVO'),
                        ('middle', 'TURN_ON_MOTOR', 'TURN_OFF_MOTOR'),
                        ('ring', 'TURN_ON_BUZZER', 'TURN_OFF_BUZZER')
                    ]

                    for finger, on_cmd, off_cmd in gesture_map:
                        is_raised = fingers[finger]
                        # State stabilization
                        if is_raised != previous_states[finger]:
                            state_times[finger] = current_time
                            previous_states[finger] = is_raised
                        elif is_raised == previous_states[finger] and is_raised is not None:
                             if current_time - state_times[finger] >= 0.5:
                                 cmd = on_cmd if is_raised else off_cmd
                                 device_controller.send_command(cmd)
                                 state_times[finger] = current_time + 10 # Rate limiting
                    

                    # 5. Multimodal Interaction (Gesture -> Trigger -> Voice)
                    if fingers['pinky']:
                        if pinky_raised_time == 0:
                            pinky_raised_time = current_time
                        
                        elapsed = current_time - pinky_raised_time
                        if elapsed >= 1.5 and not pinky_voice_activated:
                            # Context Switch: CV -> NLP
                            cv2.putText(frame, "MODE: LISTENING...", (10, 400), 
                                      cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                            cv2.imshow("AI Smart Home Controller", frame)
                            cv2.waitKey(1) 
                            
                            command = voice_recognizer.listen_and_recognize()
                            if command:
                                process_voice_command(command, device_controller)
                            
                            pinky_voice_activated = True
                        elif not pinky_voice_activated:
                             progress = int((elapsed / 1.5) * 100)
                             cv2.putText(frame, f"VOICE TRIGGER: {progress}%", (10, 400), 
                                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 165, 255), 2)
                    else:
                        pinky_raised_time = 0
                        pinky_voice_activated = False

            cv2.imshow("AI Smart Home Controller", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("Interrupted.")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        device_controller.close()

def process_voice_command(command, controller):
    """
    Semantic mapping from natural language tokens to hardware commands.
    """
    cmd_map = {
        "turn on the light": "TURN_ON_LED",
        "turn off the light": "TURN_OFF_LED",
        "open the door": "TURN_ON_SERVO",
        "close the door": "TURN_OFF_SERVO",
        "turn on the motor": "TURN_ON_MOTOR",
        "turn off the motor": "TURN_OFF_MOTOR",
        "alert on": "TURN_ON_BUZZER",
        "alert off": "TURN_OFF_BUZZER",
        "stop all devices": ["TURN_OFF_LED", "TURN_OFF_SERVO", "TURN_OFF_MOTOR", "TURN_OFF_BUZZER"]
    }
    
    # Simple semantic matching
    for key, val in cmd_map.items():
        if key in command:
            print(f"[NLP] Match Found: '{key}' -> Executing '{val}'")
            if isinstance(val, list):
                for v in val: controller.send_command(v)
            else:
                controller.send_command(val)
            return
    print(f"[NLP] No matching command found for token: '{command}'")

if __name__ == "__main__":
    main()
