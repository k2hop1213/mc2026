/*
  12차시 릴레이 - 예제 1  켜기, 끄기

  릴레이 모듈 (SZH-EK093)   트리거 점퍼 H
    IN   -> A0 (PC0)
    DC+  -> UNO 5V
    DC-  -> UNO GND
    COM  -> 외부 5V 어댑터 (+)
    NO   -> 모터 단자 1
    모터 단자 2 -> 외부 5V 어댑터 GND

  동작
    릴레이 ON 2초 -> OFF 2초 -> 반복
    ON  : COM - NO 연결    모터 회전, LED1 켜짐
    OFF : COM - NC 연결    모터 정지

  ON 일 때 '딸깍' 소리가 나는지 확인
*/

#include <Arduino.h>

const int RELAY_PIN = A0; // 릴레이 IN : A0 (PC0)

const int RELAY_ON = HIGH; // 점퍼 H : IN 이 HIGH 일 때 ON
const int RELAY_OFF = LOW; // 점퍼 L 이면 두 값을 서로 바꿈

const int ON_MS = 2000;  // 켜 두는 시간
const int OFF_MS = 2000; // 꺼 두는 시간

void relay_on() {
  digitalWrite(RELAY_PIN, RELAY_ON);
}

void relay_off() {
  digitalWrite(RELAY_PIN, RELAY_OFF);
}

void setup() {
  Serial.begin(9600);

  digitalWrite(RELAY_PIN, RELAY_OFF); // 출력으로 바꾸기 전에 꺼진 값부터
  pinMode(RELAY_PIN, OUTPUT);
}

void loop() {
  Serial.println("Relay ON");
  relay_on();
  delay(ON_MS);

  Serial.println("Relay OFF");
  relay_off();
  delay(OFF_MS);
}
