# Copyright (c) 2026 Phil Hunt

from philh_myftp_biz.db.keyring import Ring
from subprocess import check_output
from philh_myftp_biz.pc import loc
from unittest.mock import patch
from os import environ, getpid

with loc.cache.child('PID.txt').open('w') as f:
    f.write(str(getpid()))

IMAGE = "simaofsilva/noip-renewer:latest"

ring = Ring(IMAGE)
password = ring.Key("password")

if not password.exists:
    p = input("Password: ")
    password.save(p)

check_output(["docker", "pull", IMAGE])

with patch.dict(environ, {'NO_IP_PASSWORD': password.read()}):
    check_output([
        "docker", "run", "--rm",
        "-e", "NO_IP_USERNAME=philiphuntiv2@gmail.com",
        "-e", "NO_IP_PASSWORD",
        IMAGE,
    ])

