#include <Arduino.h>
#include <ESP32Servo.h>

// --------------------
// Pin Definitions
// --------------------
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
const int PWM_FREQ = 1000;
const int PWM_RESOLUTION = 16;   // 16-bit (0-65535)

const int ENA_CHANNEL = 0;
const int ENB_CHANNEL = 1;

// Servo
Servo servo;

// --------------------
// Servo
// --------------------
void setServoAngle(int angle)
{
    angle = constrain(angle, 0, 180);
    servo.write(angle);
}

// --------------------
// Motor Speed
// --------------------
void setSpeed(uint16_t speed)
{
    speed = constrain(speed, 0, 65535);

    ledcWrite(ENA_CHANNEL, speed);
    ledcWrite(ENB_CHANNEL, speed);
}

// --------------------
// Motor Direction
// --------------------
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

    // PWM setup
    ledcSetup(ENA_CHANNEL, PWM_FREQ, PWM_RESOLUTION);
    ledcAttachPin(ENA, ENA_CHANNEL);

    ledcSetup(ENB_CHANNEL, PWM_FREQ, PWM_RESOLUTION);
    ledcAttachPin(ENB, ENB_CHANNEL);

    // Servo
    servo.setPeriodHertz(50);
    servo.attach(SERVO_PIN);

    // Optional
    setServoAngle(90);

    // Set motor speed
    setSpeed(3000);
}

void loop()
{
    for (int i = 0; i < 5; i++)
    {
        /*
        setServoAngle(90);
        delay(1000);

        setServoAngle(50);
        delay(1000);

        setServoAngle(130);
        delay(1000);
        */

        forward();
        Serial.println("forward");
        delay(1000);

        stopMotors();
        delay(1000);

        backward();
        Serial.println("backward");
        delay(1000);

        stopMotors();
        delay(1000);

        Serial.println(i);
    }

    stopMotors();

    while (true)
    {
        delay(1000);
    }
}