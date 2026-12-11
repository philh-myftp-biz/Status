# Copyright (c) 2026 Phil Hunt

from philh_myftp_biz.pc.hardware import HealthStatus as HS
from philh_myftp_biz.pc.hardware import HardDrive
from philh_myftp_biz.terminal import Log
from philh_myftp_biz.db import Color
from logger2 import VERBOSE

def process_HardDrives(
    v: int = 1, 
    hdds: list[HardDrive] = None
):
    from .. import Items

    if hdds is None:
        hdds = Items.HardDrives

    VERBOSE.value = v

    for hdd in hdds:

        Log.VERB(
            f'Processing Hard Drive:\n'+ \
            f"name='{hdd.Name}'\n"+ \
            f"connected={hdd.Connected}"
        )

        # Check if disk is connected
        if hdd.Connected:

            hdd.HealthStatus = HS.RUNNING
        
            # Set FriendlyName
            if hdd.FriendlyName != hdd.Name:
                Log.VERB(f'Renaming HDD: "{hdd.FriendlyName}" to "{hdd.Name}"')
                hdd.FriendlyName = hdd.Name

            # Retire if Unhealthy
            if hdd.HealthStatus in [HS.WARNING, HS.NOTGOOD]:
                Log.VERB(f'Retiring HDD: {hdd.Name}')
                hdd.HealthStatus = HS.STOPPED

        else: # disconnected
            hdd.FriendlyName = "<Unknown Disk>"

    VERBOSE.resume()

HS_Colors = {
    HS.UNKNOWN: Color.GRAY,
    HS.HEALTHY: Color.GREEN,
    HS.WARNING: Color.YELLOW,
    HS.NOTGOOD: Color.RED,
    HS.MISSING: Color.GRAY,
    HS.RUNNING: Color.GREEN,
    HS.STOPPED: Color.RED,
}

