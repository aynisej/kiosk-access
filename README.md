# SmartCard Kiosk Access System

System that controls access to a kiosk environment based on smartcard presence.

## Features

- Auto login into XFCE when card is inserted
- Kill all user sessions when card removed
- Disable SSH access without card
- Block network interfaces without card
- Restore full access when card inserted

## Components

- access.py — main control logic
- kiosk-access.service — systemd service

## Requirements

- Kali Linux (ARM / Raspberry Pi)
- PCSC smartcard reader
- Python3 + pyscard

## Installation

Copy files:

/home/kiosk/access.py
/etc/systemd/system/kiosk-access.service

Enable service:

sudo systemctl daemon-reload
sudo systemctl enable kiosk-access
sudo systemctl start kiosk-access

## Warning

This system will:

- kill all sessions
- disable SSH
- drop network interfaces

Use carefully on remote systems.

## Author

aynisej
