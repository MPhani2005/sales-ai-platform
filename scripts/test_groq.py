from dotenv import load_dotenv
load_dotenv()
import importlib
for pkg in ('httpx','httpcore','groq'):
    try:
        m = importlib.import_module(pkg)
        print(pkg, getattr(m,'__version__', 'unknown'))
    except Exception as e:
        print(pkg, 'import failed', e)

from groq import Groq
import os, traceback
key = os.getenv('GROQ_API_KEY')
print('Using key present:', bool(key))
try:
    client = Groq(api_key=key)
    print('Groq client created:', type(client))
except Exception:
    traceback.print_exc()
