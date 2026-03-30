#!/usr/bin/env python3

import time
import subprocess
from smartcard.System import readers

CHECK_INTERVAL = 1


def log(msg):
    print(f"[ACCESS] {msg}", flush=True)


def run(cmd):
    try:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except:
        pass


def get_card():
    try:
        r = readers()
        if not r:
            return None
        conn = r[0].createConnection()
        conn.connect()
        return conn.getATR()
    except:
        return None


def kill_sessions():
    try:
        sessions = subprocess.check_output(
            ["loginctl", "list-sessions", "--no-legend"]
        ).decode()

        for s in sessions.strip().split("\n"):
            if s:
                sid = s.split()[0]
                run(["loginctl", "terminate-session", sid])
    except:
        pass


# =========================
# 🔴 NO CARD
# =========================
def block_access():
    log("[-] LOCK SYSTEM")

    kill_sessions()

    # 💀 GUI OFF + BLOCK
    run(["systemctl", "stop", "lightdm"])
    run(["systemctl", "mask", "lightdm"])

    # 💀 SSH OFF + BLOCK
    run(["systemctl", "stop", "ssh"])
    run(["systemctl", "mask", "ssh"])
    run(["systemctl", "stop", "ssh.socket"])
    run(["systemctl", "mask", "ssh.socket"])

    # 💀 kill user
    run(["pkill", "-KILL", "-u", "qweq1"])

    # 💀 network OFF
    run(["ip", "link", "set", "wlan0", "down"])
    run(["ip", "link", "set", "wlan1", "down"])
    run(["ip", "link", "set", "eth0", "down"])
    run(["rfkill", "block", "all"])


# =========================
# 🟢 CARD PRESENT
# =========================
def allow_access():
    log("[+] ACCESS GRANTED")

    # 🔓 network ON
    run(["rfkill", "unblock", "all"])
    run(["ip", "link", "set", "wlan0", "up"])
    run(["ip", "link", "set", "wlan1", "up"])
    run(["ip", "link", "set", "eth0", "up"])

    # 🔓 GUI ON
    run(["systemctl", "unmask", "lightdm"])
    run(["systemctl", "start", "lightdm"])

    # 🔓 SSH ON
    run(["systemctl", "unmask", "ssh"])
    run(["systemctl", "start", "ssh"])
    run(["systemctl", "unmask", "ssh.socket"])
    run(["systemctl", "start", "ssh.socket"])


def main():
    log("KIOSK ACCESS SYSTEM START")

    card_present = False

    while True:
        atr = get_card()

        if atr and not card_present:
            log("[+] Card inserted")
            card_present = True
            allow_access()

        elif not atr and card_present:
            log("[-] Card removed")
            card_present = False
            block_access()

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
