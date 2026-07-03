#include <Arduino.h>
#include <ESP32Servo.h>

// Pin Definitions
const int SERVO_PIN = 33;

// Motor driver direction pins
const int IN1 = 12;
const int IN2 = 14;
const int IN3 = 27;
const int IN4 = 26;

// PWM pins
const int ENA = 25;
const int ENB = 13;

// PWM settings
const int PWM_FREQ = 5000;
const int PWM_RESOLUTION = 8; 

const int ENA_CHANNEL = 1;
const int ENB_CHANNEL = 2;

// Servo
Servo servo;

// Servo
void setServoAngle(int angle)
{
  angle = constrain(angle, 0, 180);
  servo.write(angle);
}

// Motor Speed
void setSpeed(uint16_t speed)
{
  speed = constrain(speed, 0, 65535);

  ledcWrite(ENA_CHANNEL, speed);
  ledcWrite(ENB_CHANNEL, speed);
}

// Motor Direction
void forward()
{
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);

  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
}

void backward()
{
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);

  digitalWrite(IN3, LOW);
  digitalWrite(IN4, HIGH);
}

void stopMotors()
{
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);

  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

void setup()
{
  Serial.begin(115200);

  // Direction pins
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);

  ledcSetup(ENA_CHANNEL, PWM_FREQ, PWM_RESOLUTION);
  ledcAttachPin(ENA, ENA_CHANNEL);

  ledcSetup(ENB_CHANNEL, PWM_FREQ, PWM_RESOLUTION);
  ledcAttachPin(ENB, ENB_CHANNEL);

  servo.setPeriodHertz(50);
  servo.attach(SERVO_PIN);
  Serial.println("test");
  Serial.println(ESP.getFreeHeap());
  Serial.printf("Servo attached = %d\n", servo.attached());
  Serial.println("test end");

  setServoAngle(90);
  setSpeed(200);
}

void loop()
{
  for (int i = 0; i < 2; i++)
  {
    forward();
    setServoAngle(90);
    Serial.println("forward");
    delay(1000);

    stopMotors();
    setServoAngle(70);
    delay(1000);

    setServoAngle(90);
    backward();
    Serial.println("backward");
    delay(1000);

    setServoAngle(110);
    stopMotors();
    delay(1000);

    Serial.println(i);
  }
  setServoAngle(90);
  stopMotors();

  while (true)
  {
    delay(1000);
  }
}