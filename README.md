# 마이크로컨트롤러응용 2026: 차시별 실습 저장소 (Arduino Uno, PlatformIO)

> 완료된 수업 실습 저장소입니다. 기말 프로젝트는 별도 저장소 [mc2026-chameleon-lamp](https://github.com/k2hop1213/mc2026-chameleon-lamp)에 있습니다. 이 README는 저장소의 코드와 커밋만을 근거로 정리했습니다.

## 1. 한 줄 요약 + 데모

수업 원본 환경([PGH0621/mc2026](https://github.com/PGH0621/mc2026)) 위에 1~11차시 실습·과제(LED, 인터럽트, UART, ADC, 패킷 프로토콜, 타이머, NeoPixel, DHT22, 초음파, 서보, DC 모터)와 시험 대비 코드·보드 시험 도구를 쌓았습니다.

- 시연 영상, 사진: 남기지 않았습니다. 차시마다 배선도(`src/wXX_*/breadboard.svg`)가 있습니다.

## 2. 무엇을 만들었나

| 차시 | 폴더 | 내용 | 과제 |
|---|---|---|---|
| 1 | `src/w01_led` | LED, 스위치 | `assignment/` |
| 2 | `src/w02_interrupt` | 외부 인터럽트 | `assignment/` |
| 3 | `src/w03_uart` | 문자·문자열 송신, printf, 문자열 명령, 프로토콜 | `assignment/` |
| 4 | `src/w04_adc` | ADC, 조도센서 + LED (README, 회로도) | `assignment/` |
| 5 | `src/w05_protocol` | 이진 패킷, 길이, 체크섬, 응답, ADC 요청, 스위치 이벤트 | — |
| 6 | `src/w06_timer` | 오버플로·CTC 타이머, 부저, 음계 | — |
| 7 | `src/w07_neopixel` | 깜빡임, RGBW, 위치, 이동, 밝기 | `assignment/` |
| 8 | `src/w08_dht` | 온습도 출력, 습도 막대, 원시값 | — |
| 9 | `src/w09_ultrasonic` | 거리 출력, LED 막대 | `assignment/` (주차 경보기) |
| 10 | `src/w10_servo` | 펄스, 스윕, 가변저항 | — |
| 11 | `src/w11_dc_motor` | 방향, 정지 방식, PWM 속도 | — |
| 시험 | `src/exam` | Arduino 함수판 `base`, 레지스터판 `base_avr`, 풀이 `solve` | — |
| 도구 | `src/tools`, `scripts/` | 보드 점검 `hw_check`, 바이트 기록·모니터, ADC 스캔, 패킷 도구, 파서 스트레스 시험 | — |

**하지 않은 것**: 12차시(릴레이) 실습 코드는 이 저장소에 없습니다. 실습마다 결과를 측정해 기록하지는 않았습니다.

## 3. 기여 경계

| 구성 요소 | 직접 작성 | 가져옴 (출처) | AI 사용 범위 | 팀원 |
|---|---|---|---|---|
| 개발 환경 (`platformio.ini` 초기본, `scripts/setup-*`, `scripts/doctor.*`, `docs/SETUP-*`, `docs/TROUBLESHOOTING.md`, `docs/INSTRUCTOR.md`, `examples/`) | — | 수업 원본 저장소 (GH Park, 커밋 7개, 2026-09-21~22) | 원본 커밋 6개에 Claude 공동 작성 표시 | 원본 작성자 |
| 차시별 폴더 구조, 차시 환경 등록 | 구조 변경 | 원본 구조 | 공동 작성 (`27ea766` 등) | 없음 |
| 1·2·4차시 과제, 2차시 실습 수정 | 직접 (AI 표시 없는 커밋) | 강의자료 | 없음 (커밋 기준) | 없음 |
| 3·5~11차시 실습, 차시 README·배선도 | 보드에서 실행·확인 | 강의자료 예제 | **공동 작성** | 없음 |
| 시험 대비 코드, 보드 도구, 테스트 스크립트 | 보드에서 실행·확인 | — | **공동 작성** | 없음 |

- 제 커밋 25개 중 14개에 `Co-Authored-By: Claude Opus 5.5` 표시가 있습니다. 3차시 실습(`07902fd`)부터 대부분이 AI와 함께 작성되었습니다.
- 실습 코드 중 강의자료 예제를 옮긴 부분과 새로 쓴 부분은 파일 단위로 나눠 기록하지 않았습니다.

## 4. 구조와 인터페이스

- 실습 하나 = 폴더 하나 = PlatformIO 환경 하나. `platformio.ini`에 환경 52개가 `build_src_filter`로 등록되어 있습니다 (부록 3장).
- 시리얼 패킷 형식 (5차시, 시험 코드 공통): `STX CMD LEN DATA SUM ETX`.
- PC 쪽 시험: `scripts/packet_tool.py` (패킷 만들기·보내기), `scripts/stress_test.py` (쓰레기 바이트, 잘린 패킷, 연속 패킷을 보내고 응답 자동 검사), `scripts/exam_base_test.py`. 모두 보드가 연결되어 있어야 하는 시험이라 CI는 없습니다.

## 5. 평가 방법

수업 실습이라 정량 평가를 하지 않았습니다. 확인은 보드에 올려 시리얼 출력과 LED·모터 동작을 보는 방식이었고, 그 결과를 파일로 남기지 않았습니다.

## 6. 결과

실습별 측정 결과는 기록하지 않았습니다. 남아 있는 것은 코드, 차시 README(원리와 핀 표), 배선도입니다.

## 7. 문제 해결 기록

| 증상 | 원인 | 수정 | 근거 |
|---|---|---|---|
| 스위치를 빠르게 누르면 다음 누름이 사라짐 | 놓음을 놓쳐 상태가 어긋남 | 놓음을 다시 맞춰 다음 누름을 잃지 않게 | `646f1d1` |
| 수신 바이트에 패리티 오류가 섞임 | 레지스터판 수신 인터럽트가 오류 바이트도 받음 | 패리티 오류 바이트를 버림 | `646f1d1` |
| 스위치 채터링 | 누름·놓음 엣지 모두 튐 | 두 엣지 모두 디바운스 | `5a597ad` |
| 조도센서 과제의 밝음/어두움 기준 | 자료 기준값은 400 (바꾼 이유는 기록 없음) | `THRESHOLD`를 600으로 | `d960a98` |

수정 전후를 수치로 비교한 기록은 없습니다. 조도센서 기준값 600은 커밋 메시지에만 있고, 측정값은 남기지 않았습니다.

## 8. 한계와 미검증 항목

- 실습 결과를 측정하거나 사진·영상으로 남기지 않았습니다.
- AI와 함께 쓴 코드 중 어느 부분을 직접 고쳤는지 기록하지 않았습니다.
- 보드 시험 스크립트는 실제 보드 없이 돌릴 수 없고, 마지막으로 통과한 기록이 없습니다.

## 9. 재현 방법

아래 부록 1~3장을 따르세요. 요약하면 `git clone` → `scripts/setup-*.ps1|sh` → VS Code로 폴더 열기 → `scripts/doctor.*` → 원하는 환경으로 `pio run -e <env> -t upload` 입니다. 툴체인과 라이브러리 버전은 `platformio.ini`에 고정되어 있습니다.

---

# 부록: 개발 환경 안내 (수업 원본을 바탕으로 정리)

## 부록 1. 빠른 시작 (약 15분)

### 준비물
- 인터넷 연결 (최초 1회 약 400 MB 다운로드)
- **여유 디스크 공간 2 GB 이상**
- Arduino Uno 보드 + **데이터 전송용** USB-B 케이블
  - 충전 전용 케이블은 인식되지 않습니다. 이게 실습 중 1번 문제입니다.

### 1단계 — 저장소 내려받기

```bash
git clone https://github.com/k2hop1213/mc2026.git
cd mc2026
```

> **Windows 주의**: 폴더 경로에 한글·공백이 없는 곳에 두세요. `C:\dev\mc2026` 권장.
> 바탕화면(`Desktop`)은 OneDrive 동기화와 충돌하는 경우가 있습니다.

### 2단계 — 설치 스크립트 실행

OS에 맞는 것 **하나만** 실행합니다.

**Windows** (PowerShell)
```bash
powershell -ExecutionPolicy Bypass -File .\scripts\setup-windows.ps1
```

**macOS** (터미널)
```bash
bash scripts/setup-macos.sh
```

스크립트는 VS Code / Git / PlatformIO 확장을 설치하며, **아무것도 지우지 않습니다.**
이미 설치된 항목은 건너뜁니다.

### 3단계 — VS Code 로 폴더 열고 점검

1. VS Code 를 완전히 종료했다가, **이 폴더(`mc2026`)를 폴더째로** 엽니다.
   - 파일 하나만 여는 게 아니라 `File > Open Folder` 로 폴더를 열어야 합니다.
2. 우측 하단에 "PlatformIO Core 설치 중" 알림이 뜹니다. **끝날 때까지 기다립니다** (최초 5~10분).
3. 설치가 끝나면 점검 스크립트를 실행합니다.

**Windows**
```bash
powershell -ExecutionPolicy Bypass -File .\scripts\doctor.ps1
```

**macOS**
```bash
bash scripts/doctor.sh
```

마지막 줄에 `점검 통과` 가 나오면 준비 완료입니다.

상세 절차와 스크린샷 수준의 안내는 OS별 문서를 보세요.
- Windows → [docs/SETUP-Windows.md](docs/SETUP-Windows.md)
- macOS → [docs/SETUP-macOS.md](docs/SETUP-macOS.md)

---

## 부록 2. 빌드 / 업로드 / 시리얼 모니터

**두 OS의 조작 방법은 완전히 같습니다.** VS Code 맨 아래 파란 상태 표시줄을 쓰세요.

| 아이콘 | 이름 | 하는 일 |
|---|---|---|
| ✓ (체크) | Build | 컴파일만 함. 보드 없어도 됨 |
| → (오른쪽 화살표) | Upload | 컴파일 + 보드에 쓰기 |
| 🗑 (휴지통) | Clean | 빌드 캐시 삭제. 이상할 때 |
| 🔌 (플러그) | Serial Monitor | 시리얼 출력 보기 (종료: `Ctrl + C`) |

아이콘 위에 마우스를 올리면 이름이 뜹니다.
헷갈리면 **명령 팔레트**가 가장 확실합니다.

- Windows: `Ctrl + Shift + P` → `PlatformIO: Upload`
- macOS: `Cmd + Shift + P` → `PlatformIO: Upload`

> 단축키(`Ctrl+Alt+B` 등)도 있지만 OS·버전에 따라 다를 수 있으니,
> 수업에서는 **상태 표시줄 아이콘**을 기준으로 설명합니다.

### 첫 동작 확인

기본 차시(`w01_led`)는 LED/스위치 실습 코드입니다. 환경 점검만 하려면
`examples/00_env_check.cpp` 의 내용을 `src/w01_led/01_led/main.cpp` 에 잠시 덮어쓰고
업로드하세요. 다음 세 가지가 모두 되어야 합니다.

1. `L` LED 가 1초 주기로 점멸 → 업로드 성공
2. 시리얼 모니터에 `[tick N] uptime = N s` 출력 → 수신 정상
3. 모니터에 글자 입력 + Enter → 그대로 되돌아옴 → 송신 정상

확인이 끝나면 `git checkout src/w01_led/01_led/main.cpp` 로 실습 코드를 되돌립니다.

---

## 부록 3. 폴더 구조

```
mc2026/
├── platformio.ini      ← 툴체인 버전이 고정된 핵심 파일. 함부로 고치지 말 것
├── src/                ← 차시별 실습 코드. 주차 폴더 아래에 실습 하나 = 폴더 하나
│   ├── w01_led/
│   │   ├── 01_led/main.cpp         ← 1주차 실습 (LED / 스위치)
│   │   └── assignment/main.cpp     ← 1주차 과제
│   ├── w02_interrupt/
│   │   ├── 01_interrupt/main.cpp   ← 2주차 실습 (인터럽트)
│   │   └── assignment/main.cpp     ← 2주차 과제
│   └── w03_uart/
│       ├── 01_tx_char/main.cpp     ← 3주차 실습 (UART)
│       ├── ...
│       └── 05_protocol/main.cpp
├── examples/           ← 참고용 예제. 컴파일되지 않음
├── include/            ← 공용 헤더(.h)
├── lib/                ← 직접 만든 라이브러리
├── .vscode/            ← 편집기 설정 (팀 공용, 커밋됨)
├── scripts/            ← 설치·점검 스크립트
├── docs/               ← 설치 안내 / 문제 해결
└── .pio/               ← 빌드 산출물. 자동 생성되며 git 에 올라가지 않음
```

### 차시 추가하기

1. 주차 폴더 아래에 `src/w04_xxx/01_yyy/main.cpp` 를 만들고 `setup()` / `loop()` 를 작성합니다.
   과제는 같은 주차 폴더의 `assignment/` 에 둡니다.
2. `platformio.ini` 맨 아래에 환경을 등록합니다. 필터에는 실습 폴더까지 적습니다.
   ```ini
   [env:w04_yyy]
   build_src_filter = +<w04_xxx/01_yyy/>
   ```
3. VS Code 하단 상태 표시줄에서 `env:w04_yyy` 를 고르고 빌드/업로드합니다.
   (`default_envs` 를 바꿔 두면 `Default` 일 때 그 차시가 올라갑니다.)

- 주차 폴더 이름은 `w` + 두 자리 숫자 + `_` + 영문 소문자 주제 (예: `w03_uart`), 환경 이름도 `w` + 두 자리 숫자로 시작합니다.
- 필터는 반드시 `main.cpp` 가 들어 있는 실습 폴더 하나만 가리켜야 합니다. 주차 폴더(`+<w03_uart/>`)를 통째로 넣거나
  `src/` · 주차 폴더 바로 아래에 `main.cpp` 를 두면 실습끼리 겹쳐 `multiple definition` 오류가 납니다.
- `[env:uno]` 는 설치 점검(`doctor`)이 쓰므로 지우거나 다른 차시를 덧붙이지 마세요.

---

## 부록 4. 라이브러리 추가하는 법

라이브러리를 **폴더에 복사하지 마세요.** `platformio.ini` 의 `lib_deps` 에
**버전까지** 적으면 두 OS가 같은 버전을 자동으로 내려받습니다.

```ini
[env:uno]
board = uno
lib_deps =
	adafruit/Adafruit SSD1306@2.5.13
	paulstoffregen/OneWire@2.3.8
```

라이브러리 이름은 <https://registry.platformio.org/> 에서 검색합니다.
버전 번호(`@2.5.13`)를 빼면 학생마다 다른 버전이 깔려 "제 PC에선 되는데요" 상황이 생깁니다.

---

## 부록 5. 왜 Arduino IDE 가 아니라 PlatformIO 인가

| | Arduino IDE | PlatformIO |
|---|---|---|
| 버전 고정 | 각자 설치한 버전 사용 | `platformio.ini` 로 프로젝트 단위 고정 |
| 라이브러리 | 전역 설치, 충돌 잦음 | 프로젝트별 격리 |
| 자동완성 | 약함 | VS Code C/C++ 수준 |
| Git 연동 | 별도 | 편집기에 내장 |
| OS 차이 | 설정이 각자 다름 | 설정 파일이 저장소에 포함 |

핵심은 **`platformio.ini` 한 파일이 저장소에 들어 있다는 것**입니다.
누가 어떤 OS에서 clone 하든 같은 컴파일러, 같은 코어, 같은 라이브러리 버전을 씁니다.

---

## 부록 6. 문제가 생기면

1. 먼저 [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) 에서 **증상**으로 찾아보세요.
2. 그래도 안 되면 조교에게 문의할 때 아래를 **그대로 복사**해서 보내주세요.
   - 사용 OS와 버전
   - `doctor` 스크립트 실행 결과 전체
   - VS Code 하단 터미널의 빨간 오류 메시지 전체 (일부 말고 전체)
