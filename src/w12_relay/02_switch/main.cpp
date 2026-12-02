/*
  12차시 릴레이 - 예제 2  스위치로 켜고 끄기

  릴레이 모듈 (SZH-EK093)   트리거 점퍼 H
    IN   -> A0 (PC0)
    DC+  -> UNO 5V
    DC-  -> UNO GND
    COM, NO -> 예제 1 과 같음 (모터)

  보드
    SW1  -> D10 (PB2)   누르면 LOW
    LED  -> D2          릴레이 상태 표시  (Active Low)

  동작
    SW1 을 누를 때마다 릴레이가 ON <-> OFF 로 바뀜
    누르고 있는 동안에는 한 번만 바뀜
    스위치가 튀는 동안(20ms)은 무시  (채터링 제거)
*/

#include <Arduino.h>

const int RELAY_PIN = A0; // 릴레이 IN : A0 (PC0)
const int SW1_PIN = 10;   // SW1      : D10 (PB2)
const int LED_PIN = 2;    // 상태 LED : D2 (Active Low)

const int RELAY_ON = HIGH; // 점퍼 H : IN 이 HIGH 일 때 ON
const int RELAY_OFF = LOW; // 점퍼 L 이면 두 값을 서로 바꿈

const unsigned long DEBOUNCE_MS = 20;

bool relay_state = false;       // 지금 릴레이가 켜져 있는가
bool sw_last = HIGH;            // 지난번에 읽은 스위치 값
unsigned long sw_changed_ms = 0;
bool sw_stable = HIGH;          // 채터링을 걸러낸 값

void relay_write(bool on) {
  relay_state = on;
  digitalWrite(RELAY_PIN, on ? RELAY_ON : RELAY_OFF);
  digitalWrite(LED_PIN, on ? LOW : HIGH); // Active Low

  Serial.println(on ? "Relay ON" : "Relay OFF");
}

void setup() {
  Serial.begin(9600);

  digitalWrite(RELAY_PIN, RELAY_OFF); // 출력으로 바꾸기 전에 꺼진 값부터
  pinMode(RELAY_PIN, OUTPUT);
  digitalWrite(LED_PIN, HIGH);
  pinMode(LED_PIN, OUTPUT);
  pinMode(SW1_PIN, INPUT_PULLUP);

  relay_write(false);
}

void loop() {
  bool sw = digitalRead(SW1_PIN);

  if (sw != sw_last) { // 값이 바뀌면 시각을 다시 기록
    sw_last = sw;
    sw_changed_ms = millis();
  }

  // 20ms 동안 같은 값이면 진짜로 바뀐 것
  if (sw != sw_stable && millis() - sw_changed_ms >= DEBOUNCE_MS) {
    sw_stable = sw;

    if (sw_stable == LOW) { // 누른 순간에만 전환
      relay_write(!relay_state);
    }
  }
}
