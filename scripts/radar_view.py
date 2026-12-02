"""기말 프로젝트 - 초음파 레이더 PC 화면

보드(src/project_radar)가 보내는 [각도, 거리] 패킷을 받아 반원 레이더에 그린다.
터미널에서 명령을 입력하면 보드로 패킷을 보낸다.

실행
  python scripts/radar_view.py           포트 목록
  python scripts/radar_view.py COM3      연결
  python scripts/radar_view.py COM3 --text   그래프 없이 글자로만

필요한 것 : pyserial (필수), matplotlib (그래프)
  둘 다 있는 Python 이 없으면 한 번만 설치한다.
    ~/.platformio/penv/Scripts/python.exe -m pip install matplotlib
  그 뒤에는 위 python 대신 ~/.platformio/penv/Scripts/python.exe 로 실행한다.
  (이 PC 의 기본 python 에는 pyserial 이 아닌 같은 이름의 'serial' 패키지가 깔려 있어 포트를 못 연다)

터미널 명령
  start / stop      스캔 시작 / 멈춤          (CMD 0x01 / 0x02)
  alarm 25          경보 거리 25cm            (CMD 0x03, DATA 1바이트)
  scan / lock       모드                     (CMD 0x04, DATA 0 / 1)
  bad               체크섬을 일부러 틀리게 보낸다 -> 오류 응답 확인
  q                 끝내기

업로드할 때는 이 프로그램을 끈다. (포트를 잡고 있으면 업로드가 실패한다)
"""

import argparse
import math
import sys
import threading
import time

STX, ETX = 0x02, 0x03
CMD_START, CMD_STOP, CMD_ALARM, CMD_MODE = 0x01, 0x02, 0x03, 0x04
CMD_SCAN, CMD_STATUS, CMD_ERROR = 0x10, 0x11, 0xFF
NO_OBJECT = 0xFFFF
RANGE_CM = 200

ERRORS = {1: "LEN 너무 큼", 2: "ETX 아님", 3: "SUM 틀림", 4: "시간 초과",
          5: "없는 명령", 6: "LEN 안 맞음", 7: "값 범위 밖"}


def build_packet(cmd, data=b"", bad_sum=False):
    """STX CMD LEN DATA... SUM ETX   (SUM = CMD + LEN + DATA 의 하위 8비트)"""
    body = bytes([cmd, len(data)]) + bytes(data)
    checksum = sum(body) & 0xFF
    if bad_sum:
        checksum = (checksum + 1) & 0xFF
    return bytes([STX]) + body + bytes([checksum, ETX])


class Radar:
    """보드에서 받은 값을 모아 두는 곳 (수신 스레드가 쓰고 화면이 읽는다)"""

    def __init__(self):
        self.lock = threading.Lock()
        self.points = {}  # 각도 -> 거리 (cm)
        self.angle = 90
        self.running, self.mode, self.alarm = 1, 0, 20


class PacketReader:
    """보드와 같은 상태 기계로 바이트를 하나씩 받아 패킷을 만든다"""

    def __init__(self, on_packet):
        self.on_packet = on_packet
        self.state = "STX"
        self.cmd = self.length = self.sum = 0
        self.data = bytearray()

    def feed(self, c):
        if self.state == "STX":
            if c == STX:
                self.state = "CMD"
        elif self.state == "CMD":
            self.cmd, self.sum, self.state = c, c, "LEN"
        elif self.state == "LEN":
            self.length, self.data = c, bytearray()
            self.sum = (self.sum + c) & 0xFF
            self.state = "DATA" if c > 0 else "SUM"
        elif self.state == "DATA":
            self.data.append(c)
            self.sum = (self.sum + c) & 0xFF
            if len(self.data) == self.length:
                self.state = "SUM"
        elif self.state == "SUM":
            self.state = "ETX" if c == self.sum else "STX"
            if c != self.sum:
                print("[PC] 받은 패킷 체크섬 틀림 -> 버림")
        else:
            if c == ETX:
                self.on_packet(self.cmd, bytes(self.data))
            self.state = "STX"


def handle_packet(radar, cmd, data):
    with radar.lock:
        if cmd == CMD_SCAN and len(data) == 3:
            angle, dist = data[0], (data[1] << 8) | data[2]
            radar.angle = angle
            radar.points[angle] = None if dist == NO_OBJECT else dist
        elif cmd == CMD_STATUS and len(data) == 3:
            radar.running, radar.mode, radar.alarm = data
            print(f"[상태] {'RUN' if data[0] else 'STOP'}  {'SCAN' if data[1] == 0 else 'LOCK'}  경보 {data[2]}cm")
        elif cmd == CMD_ERROR and len(data) == 1:
            print(f"[오류 응답] {data[0]} : {ERRORS.get(data[0], '?')}")
        elif cmd & 0x80:
            print(f"[ACK] 명령 0x{cmd & 0x7F:02X} 성공")


def reader_thread(port, radar, stop):
    parser = PacketReader(lambda c, d: handle_packet(radar, c, d))
    while not stop.is_set():
        for c in port.read(64):
            parser.feed(c)


def console_thread(port, stop):
    while not stop.is_set():
        try:
            words = input("> ").strip().lower().split()
        except EOFError:
            break
        if not words:
            continue
        w = words[0]
        if w == "q":
            stop.set()
        elif w == "start":
            port.write(build_packet(CMD_START))
        elif w == "stop":
            port.write(build_packet(CMD_STOP))
        elif w == "alarm" and len(words) == 2 and words[1].isdigit():
            port.write(build_packet(CMD_ALARM, [int(words[1]) & 0xFF]))
        elif w in ("scan", "lock"):
            port.write(build_packet(CMD_MODE, [0 if w == "scan" else 1]))
        elif w == "bad":
            port.write(build_packet(CMD_START, bad_sum=True))
        else:
            print("start | stop | alarm N | scan | lock | bad | q")


def run_plot(radar, stop):
    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation

    plt.rcParams["font.family"] = ["Malgun Gothic", "AppleGothic", "DejaVu Sans"]
    fig = plt.figure("초음파 레이더", figsize=(8, 5))
    ax = fig.add_subplot(projection="polar")
    ax.set_thetamin(0)
    ax.set_thetamax(180)
    ax.set_rlim(0, RANGE_CM)
    ax.set_facecolor("#0b1a0b")
    ax.grid(color="#2e6b2e")
    dots = ax.scatter([], [], s=30)
    (beam,) = ax.plot([], [], color="#4fc3f7", lw=2)
    title = ax.set_title("")

    def update(_):
        if stop.is_set():
            plt.close(fig)
            return dots, beam
        with radar.lock:
            pts = [(a, d) for a, d in radar.points.items() if d is not None]
            angle, alarm = radar.angle, radar.alarm
            status = f"{'RUN' if radar.running else 'STOP'} · {'SCAN' if radar.mode == 0 else 'LOCK'} · 경보 {alarm}cm"
        if pts:
            dots.set_offsets([(math.radians(a), d) for a, d in pts])
            dots.set_color(["#ff3b30" if d <= alarm else "#ffcc00" if d <= 50 else "#34c759" for _, d in pts])
        else:
            dots.set_offsets([[0, 0]])
            dots.set_color(["none"])
        beam.set_data([math.radians(angle)] * 2, [0, RANGE_CM])
        title.set_text(status)
        return dots, beam

    anim = FuncAnimation(fig, update, interval=100, cache_frame_data=False)  # noqa: F841 (참조를 잡아 둔다)
    plt.show()
    stop.set()


def run_text(radar, stop):
    """matplotlib 이 없을 때 : 한 편도가 끝날 때마다 가장 가까운 물체를 글자로"""
    last = None
    while not stop.is_set():
        time.sleep(0.2)
        with radar.lock:
            angle = radar.angle
            pts = [(d, a) for a, d in radar.points.items() if d is not None]
        if angle != last:
            last = angle
            near = f"가장 가까움 {min(pts)[0]}cm @ {min(pts)[1]}도" if pts else "물체 없음"
            print(f"\r각도 {angle:3d}   {near}        ", end="", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("port", nargs="?")
    ap.add_argument("--baud", type=int, default=9600)
    ap.add_argument("--text", action="store_true", help="그래프 없이 글자로")
    args = ap.parse_args()

    try:
        global serial
        import serial
        from serial.tools import list_ports
    except ImportError:
        sys.exit("pyserial 이 없다. 파일 맨 위 설명대로 PlatformIO 의 Python 으로 실행한다.")

    use_plot = not args.text
    if use_plot:
        try:
            import matplotlib  # noqa: F401
        except ImportError:
            print("matplotlib 이 없어 글자로만 보여 준다. (설치 방법은 파일 맨 위 설명)")
            use_plot = False

    if not args.port:
        for p in list_ports.comports():
            print(p.device, "-", p.description)
        sys.exit("포트를 적어서 다시 실행한다. 예) python scripts/radar_view.py COM5")

    port = serial.Serial(args.port, args.baud, timeout=0.05)
    print("연결됨. 보드가 리셋되는 동안 2초 기다린다...")
    time.sleep(2)

    radar, stop = Radar(), threading.Event()
    threading.Thread(target=reader_thread, args=(port, radar, stop), daemon=True).start()
    threading.Thread(target=console_thread, args=(port, stop), daemon=True).start()
    print("명령 : start | stop | alarm N | scan | lock | bad | q   (그래프 창을 닫아도 끝난다)")

    try:
        if use_plot:
            run_plot(radar, stop)
        else:
            run_text(radar, stop)
    except KeyboardInterrupt:
        pass
    finally:
        stop.set()
        port.close()


if __name__ == "__main__":
    main()
