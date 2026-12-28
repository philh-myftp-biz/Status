# Copyright (c) 2026 Phil Hunt

from git.exc import InvalidGitRepositoryError
from philh_myftp_biz.modules import Repo
from philh_myftp_biz.terminal import Log
from philh_myftp_biz.web import URL
from philh_myftp_biz.pc import NAME
from warnings import filterwarnings
from philh_myftp_biz.pc import Path
from subprocess import run as _run
from typing import Literal
from sys import executable

filterwarnings("ignore", category=RuntimeWarning, message=".*found in sys.modules.*")

IS_SERVER: bool = (NAME == 'PC-1')

this = Path(__file__).parent

try:
    main_repo = Repo('E:/')
except (FileNotFoundError, InvalidGitRepositoryError):
    main_repo = None

def pip(*args) -> None:
    _run([executable, '-m', 'pip', *args])

def shutdown(
    m: Literal['s', 'r'],
    t: str,
) -> None:
    from . import Items

    # Show Prompt to abort shutdown
    Items.Modules[0].start('vbs/abort')

    # Restart the Server
    _run([
        'shutdown',
        '/'+m,
        '/t', t
    ])

_alert_url = URL("https://script.google.com/macros/s/AKfycbxLMSyiCEk5D2l7UmPUAzLVJ1BbGoRryuoiP718py2xJDD2fSM1GW4GDhuYqdHVH_EbtQ/exec")

def alert(msg:str, items:bool) -> None:
    from .run.Api import get_data
    from . import Items

    Log.MAIN(msg)

    # Show Alert Box
    Items.Modules[0].start('vbs/alert', msg)

    if IS_SERVER:

        body = {
            'message': msg,
            'doAlert': False,
        }

        if items:
            body['items'] = get_data(
                *Items.VirtualDisks,
                *Items.HardDrives,
                *Items.PCIeCards,
            )

        _alert_url.copy(body=body).post()

