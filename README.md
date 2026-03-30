# SmartCard Kiosk Access System

Hardware-enforced access control system for Linux kiosks using smart cards (PC/SC).

## Overview

This project controls system access using a smart card.

Without card:
- GUI disabled
- SSH disabled
- Network disabled

With card:
- GUI enabled
- SSH enabled
- Network restored

## Installation

Install dependencies:

sudo apt install pcscd pcsc-tools python3-pyscard

Copy files:

sudo cp access.py /home/kiosk/
sudo cp kiosk-access.service /etc/systemd/system/

Enable service:

sudo systemctl daemon-reload
sudo systemctl enable kiosk-access
sudo systemctl start kiosk-access

Disable SSH autostart:

sudo systemctl disable ssh
sudo systemctl disable ssh.socket

## Usage

Insert card → unlock system  
Remove card → lock system
