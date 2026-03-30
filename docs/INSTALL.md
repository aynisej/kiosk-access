# Installation Guide

## 1. Install dependencies

sudo apt update
sudo apt install pcscd python3-pyscard -y

## 2. Copy files

sudo cp kiosk-access.service /etc/systemd/system/
sudo cp access.py /home/kiosk/

## 3. Enable service

sudo systemctl daemon-reload
sudo systemctl enable kiosk-access
sudo systemctl start kiosk-access

## 4. Configure LightDM autologin

Edit:

/etc/lightdm/lightdm.conf

Add:

[Seat:*]
autologin-user=qweq1
autologin-user-timeout=0
user-session=xfce

## 5. Reboot

sudo reboot
