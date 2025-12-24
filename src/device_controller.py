import serial
import time

class DeviceController:
    def __init__(self, port='COM5', baud_rate=9600):
        try:
            self.arduino = serial.Serial(port, baud_rate, timeout=1)
            time.sleep(2) # Wait for connection to stabilize
            print(f"Connected to Arduino on {port}")
            self.connected = True
        except Exception as e:
            print(f"Error connecting to Arduino: {e}")
            self.connected = False

    def send_command(self, command):
        if self.connected:
            try:
                # Add newline as expected by Arduino
                full_command = f"{command}\n".encode()
                self.arduino.write(full_command)
                print(f"Sent: {command}")
            except Exception as e:
                print(f"Error sending command: {e}")
        else:
            print(f"Simulation Mode (Not connected): {command}")

    def close(self):
        if self.connected:
            self.arduino.close()
