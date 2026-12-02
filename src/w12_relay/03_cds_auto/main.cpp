/*
  12차시 릴레이 - 예제 3  어두워지면 자동으로 켜기

  릴레이 모듈 (SZH-EK093)   트리거 점퍼 H
    IN   -> A0 (PC0)
    DC+  -> UNO 5V
    DC-  -> UNO GND
    COM, NO -> 예제 1 과 같음 (부하)

  보드
    조도센서 -> A3 (ADC3)   밝을수록 값이 큼

  동작
    어두워지면 (ADC < 350)  릴레이 ON
    밝아지면   (ADC > 450)  릴레이 OFF
    350 ~ 450 사이에서는 그대로 유지  (히스테리시스)
    한 번 바뀌면 3초 동안은 다시 바꾸지 않음  (접점 보호)

  기준값을 하나만 쓰면 경계에서 릴레이가 '딸깍딸깍' 떨고
  접점 수명이 빠르게 줄어든다
  두 값은 강의실 밝기에 맞게 조절
*/

#include <Arduino.h>

const int RELAY_PIN = A0; // 릴레이 IN : A0 (PC0)
const int CDS_PIN = A3;   // 조도센서 : A3 (ADC3)

const int RELAY_ON = HIGH; // 점퍼 H : IN 이 HIGH 일 때 ON
const int RELAY_OFF = LOW; // 점퍼 L 이면 두 값을 서로 바꿈

const int DARK_LEVEL = 350;  // 이보다 작아지면 어두움
const int LIGHT_LEVEL = 450; // 이보다 커지면 밝음

const unsigned long MIN_HOLD_MS = 3000; // 바뀐 뒤 최소 유지 시간
const unsigned long PRINT_MS = 500;     // 시리얼 출력 간격

bool relay_state = false;
unsigned long relay_changed_ms = 0;
unsigned long print_ms = 0;

void relay_write(bool on) {
  relay_state = on;
  relay_changed_ms = millis();
  digitalWrite(RELAY_PIN, on ? RELAY_ON : RELAY_OFF);
}

void setup() {
  Serial.begin(9600);

  digitalWrite(RELAY_PIN, RELAY_OFF); // 출력으로 바꾸기 전에 꺼진 값부터
  pinMode(RELAY_PIN, OUTPUT);
}

void loop() {
  int adc = analogRead(CDS_PIN); // 0 ~ 1023,  밝을수록 큼

  // 마지막으로 바뀐 뒤 3초가 지나야 다시 바꿀 수 있음
  if (millis() - relay_changed_ms >= MIN_HOLD_MS) {
    if (relay_state == false && adc < DARK_LEVEL) {
      relay_write(true);
    } else if (relay_state == true && adc > LIGHT_LEVEL) {
      relay_write(false);
    }
  }

  if (millis() - print_ms >= PRINT_MS) {
    print_ms = millis();
    Serial.print("ADC ");
    Serial.print(adc);
    Serial.println(relay_state ? "   Relay ON" : "   Relay OFF");
  }
}
