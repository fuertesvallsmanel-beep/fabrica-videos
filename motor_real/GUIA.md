# Motor real (Blender) — interior del cos semirealista
Prova del 27/12/2026. Per fora, el Tito pla de sempre (`motor3d/estils/tinta.html`); **per dins, render real** (llum que travessa la carn, humitat, desenfocament).
- **Instal·lar** (no queda guardat entre sessions): `python3 -m venv /tmp/bl/v && /tmp/bl/v/bin/pip install bpy` (≈ 1 min; 5.3.1).
- **`real.py`**: `neta()`, materials `carn()` (sang, dermis, greix…), `membrana()` (paret d'un vas, bombolles, saliva), `tub`, `graella`, `esfera`, `globul`, `llum`, `camera`, `posa`.
- **Una escena** = un fitxer amb `munta()` (geometria, una vegada) i `estat(S, t)` (què es mou). Exemple: `mosquit.py`.
- **Provar**: `python mosquit.py /tmp/bl/q 0.5,2.9,6.6 360 6` (≈ 10 s per imatge). **Animar** (reprenible): `python anima.py mosquit /tmp/bl/f 0 7.1 15 540 6` → ≈ 12–19 s per fotograma sense GPU; 15 fps i després 30 amb `minterpolate`.
- **Capes 2D al damunt**: `motor3d/estils/capa.py` (PNG transparent) amb `?prova=…`.
- **Lliçons**: poques fibres (52, no 95: és soroll i dobla el temps) · subsuperfície `BURLEY` · focus tipus `DISK` · posicions repartides amb números sense relació entre ells (angle auri amb posició àuria = tot en filera) · color per funció · fora de nit blava, dins càlid.
