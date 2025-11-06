# 💻 CG_25.2_8001_Trabalhos

Repositório das atividades de **Computação Gráfica (CG_25.2_8001)**.  
Cada pasta representa uma Atividade Continuada (AC).

---

## 📚 Estrutura
- `AC03/` — Cores, Visão e Sensoriamento Remoto  
  Contém parte teórica e prática integradas (respostas, código e imagens geradas).  
  - `src/` — scripts Python  
  - `notebooks/` — notebooks Jupyter  
  - `docs/figuras/` — imagens (True Color, False Color, NDVI)  
  - `requirements.txt` — dependências

---

## 🚀 Como executar (AC03)
```bash
git clone https://github.com/rbarbosarj/CG_25.2_8001_Trabalhos.git
cd CG_25.2_8001_Trabalhos
python -m venv .venv
# mac / linux
source .venv/bin/activate
# windows (PowerShell)
.venv\Scripts\Activate.ps1
pip install -r AC03/requirements.txt
python AC03/src/ac03_colors_remote_sensing.py --out ../docs/figuras
