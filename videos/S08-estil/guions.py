import json,pathlib
G=json.loads((pathlib.Path(__file__).parent/'guions.json').read_text())
VEU=lambda k:G[k];CFG={k:{'sub':1470} for k in G}
