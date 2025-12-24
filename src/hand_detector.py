import cv2
import mediapipe as mp

class HandDetector:
    """
    Abstractions for the AI Computer Vision pipeline using MediaPipe.
    Handles loading the Palm Detection and Hand Landmark models, frame preprocessing,
    and inference execution.
    """
    def __init__(self, max_num_hands=1, min_detection_confidence=0.7):
        """
        Initialize the Hand Landmark Model pipeline.
        
        Args:
            max_num_hands (int): Maximum number of hands to detect.
            min_detection_confidence (float): Confidence threshold (0.0-1.0) for the detection model 
                                            to consider a successful detection.
        """
        self.mp_hands = mp.solutions.hands
        # Initialize the Graph for the Hand Landmark Model
        self.hands = self.mp_hands.Hands(
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence
        )
        self.mp_draw = mp.solutions.drawing_utils

    def process_frame(self, frame):
        """
        Preprocesses the frame and runs the inference engine.
        
        Args:
            frame (np.array): Raw BGR frame input from OpenCV.
            
        Returns:
            NamedTuple: Results containing MultiHandLandmarks if detected.
        """
        # Convert BGR (OpenCV default) to RGB (Model requirement)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Run synchronous inference
        results = self.hands.process(rgb_frame)
        return results

    def draw_landmarks(self, frame, hand_landmarks):
        """
        Visualizes the 21 3D hand landmarks and their connections on the frame.
        """
        self.mp_draw.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)

    def is_thumb_raised(self, landmarks):
        """
        Heuristic to determine thumb state based on landmark coordinates relative to the wrist.
        """
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]
        wrist = landmarks[0]

        # Check if right or left hand (assuming palm facing camera)
        is_right_hand = thumb_tip.x < wrist.x
        
        if is_right_hand:
            return thumb_tip.x < thumb_ip.x
        else:
            return thumb_tip.x > thumb_ip.x

    def is_index_raised(self, landmarks):
        return landmarks[8].y < landmarks[6].y

    def is_middle_raised(self, landmarks):
        return landmarks[12].y < landmarks[10].y

    def is_ring_raised(self, landmarks):
        return landmarks[16].y < landmarks[14].y

    def is_pinky_raised(self, landmarks):
        return landmarks[20].y < landmarks[18].y
