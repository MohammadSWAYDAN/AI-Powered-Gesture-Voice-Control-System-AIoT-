/**
 * @file SmartHomeController.ino
 * @brief Arduino Firmware for Gesture Controlled Smart Home
 * 
 * Handles Serial communication from Python to control:
 * - LED (Pin 13)
 * - Servo Motor (Pin 9)
 * - DC Motor (Pin 3)
 * - Buzzer (Pin 8)
 * - I2C LCD Data Display
 * 
 * @author [Your Name/GitHub Username]
 * @date 2025
 */

#include <Servo.h>
#include <Wire.h>
#include <LiquidCrystal.h>
#include <LiquidCrystal_I2C.h> 

// Define pins for devices
const int LED_PIN = 13;
const int SERVO_PIN = 9; // Pin for the servo motor
const int MOTOR_PIN = 3; // Pin for the DC motor
const int BUZZER_PIN = 8; // Pin for the active buzzer

// Set the LCD address (usually 0x27 or 0x3F)
LiquidCrystal_I2C lcd(0x27, 16, 2); // (address, columns, rows)

// Create servo object
Servo myServo;

void setup() {
  // Initialize serial communication
  Serial.begin(9600);
  lcd.init();            // Initialize LCD
  lcd.backlight();       // Turn on backlight
  lcd.print("Ready!");

  // Initialize pins
  pinMode(LED_PIN, OUTPUT);
  myServo.attach(SERVO_PIN); // Attach the servo to pin 9
  pinMode(MOTOR_PIN, OUTPUT); // Attach the DC motor to pin 3
  pinMode(BUZZER_PIN, OUTPUT); // Attach the buzzer to pin 8
}

void loop() {
  if (Serial.available()) {
    String command = Serial.readStringUntil('\n');  // Read command until newline
    if (command == "TURN_ON_LED") {
      digitalWrite(LED_PIN, HIGH);  // Turn on LED
      Serial.println("LED turned ON.");
      lcd.clear();
      lcd.print("LED ON");

    } else if (command == "TURN_OFF_LED") {
      digitalWrite(LED_PIN, LOW);   // Turn off LED
      Serial.println("LED turned OFF.");
      lcd.clear();
      lcd.print("LED OFF");

    } else if (command == "TURN_ON_SERVO") {
      myServo.write(180);           // Move servo to 180°
      Serial.println("Servo turned ON.");
      lcd.clear();
      lcd.print("DOOR IS OPEN");

    } else if (command == "TURN_OFF_SERVO") {
      myServo.write(0);             // Reset servo to 0°
      Serial.println("Servo turned OFF.");
      lcd.clear();
      lcd.print("DOOR IS CLOSE");

    } else if (command == "TURN_ON_MOTOR") {
      digitalWrite(MOTOR_PIN, HIGH); // Turn on DC motor
      Serial.println("DC Motor turned ON.");
      lcd.clear();
      lcd.print("MOTOR ON");

    } else if (command == "TURN_OFF_MOTOR") {
      digitalWrite(MOTOR_PIN, LOW);  // Turn off DC motor
      Serial.println("DC Motor turned OFF.");
      lcd.clear();
      lcd.print("MOTOR OFF");

    } else if (command == "TURN_ON_BUZZER") {
      digitalWrite(BUZZER_PIN, HIGH); // Turn on buzzer
      Serial.println("Buzzer turned ON.");
      lcd.clear();
      lcd.print("ALERT!!!!");

    } else if (command == "TURN_OFF_BUZZER") {
      digitalWrite(BUZZER_PIN, LOW); // Turn off buzzer
      Serial.println("Buzzer turned OFF.");
      lcd.clear();
      lcd.print("IT'S OK");

    }
  }
}