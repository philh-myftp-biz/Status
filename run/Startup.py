# Copyright (c) 2026 Phil Hunt

from philh_myftp_biz.web import FirewallException
from philh_myftp_biz.process import Process
from .. import alert, shutdown, main_repo
from philh_myftp_biz.terminal import Log
from . import process_HardDrives
from logger2 import VERBOSE
from .. import Items

# ===============================================================================================================

Log.INFO('Checking for issues with PCIe Cards')

if not all(c.Connected for c in Items.PCIeCards):
    
    alert('Restarting due to PCIe card error', items=False)

    shutdown('r', '30')

    exit()

# ===============================================================================================================

process_HardDrives()

# ===============================================================================================================

Log.INFO('Processing Virtual Disks')

# Iter through Virtual Disks
for vdisk in Items.VirtualDisks:

    Log.VERB(
        f'Processing Virtual Disk:\n'+ \
        f"name='{vdisk.Name}'\n"+ \
        f"connected={vdisk.Connected}"
    )

    Log.VERB(f'Connecting Virtual Disk: {vdisk.Name}')

    vdisk.Connected = True

# ==================================================
# FIREWALL

FirewallException('RDP').set(3389)
FirewallException('SSH').set(22)

# ===============================================================================================================

# Remove the 'Nvidia Display Manager' Popup
for proc in Process.from_name("*NVDisplay*"):
    proc.stop()

# If any virtual disks are missing
if any(not d.Connected for d in Items.VirtualDisks):

    alert('Startup Failed: Virtual Disk Failure', items=True)

# If all mounts exist
else:

    alert('Startup Complete', items=True)

    #==============
    # Modules

    Log.INFO('Installing Modules')

    # Iter through all main modules
    for mod in Items.Modules:

        Log.VERB(f'Installing Module: {mod}')

        # Install/Update all dependencies
        mod.install(show=VERBOSE)

    #==============
    # Services
    
    Log.INFO('Starting Services')

    # Start All Services
    for service in Items.Services:
        if service.enabled:
            service.start()

    #==============

    main_repo and main_repo.update_submodules(force=True)

    #==============

# ===============================================================================================================
