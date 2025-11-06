"""
# 🌈 AC03 — Cores, Visão e Sensoriamento Remoto

## 1. Como o olho humano percebe cores
O olho humano possui células fotorreceptoras chamadas **cones**, responsáveis pela percepção de cores.
Existem três tipos:
- **L (vermelho)**: sensível a comprimentos de onda longos (~560–700 nm)
- **M (verde)**: sensível a comprimentos intermediários (~530 nm)
- **S (azul)**: sensível a comprimentos curtos (~420 nm)

O cérebro combina os estímulos desses cones, permitindo a percepção de milhões de cores — base do modelo RGB.

---

## 2. Diferença entre RGB e CMYK
- **RGB (Red, Green, Blue)** → modelo **aditivo**, baseado na soma de luzes.  
  Usado em **telas e monitores**.  
  Exemplo: televisão, computador.
- **CMYK (Cyan, Magenta, Yellow, Black)** → modelo **subtrativo**, baseado na absorção de pigmentos.  
  Usado em **impressoras e materiais físicos**.  
  Exemplo: revistas e panfletos.

---

## 3. Cor aditiva e subtrativa
- **Aditiva**: combina luzes coloridas → quanto mais luz, mais brilho.  
  Exemplo: telas RGB.
- **Subtrativa**: combina pigmentos → quanto mais mistura, mais escuro.  
  Exemplo: impressão CMYK.

---

## 4. Sensoriamento remoto e espaços de cor
Sensores de satélite (ex.: **Landsat**, **Sentinel-2**) capturam a superfície da Terra em várias bandas espectrais.
A combinação dessas bandas forma diferentes **espaços de cor**.

### Principais:
1. **RGB (True Color)** — bandas (4, 3, 2): visual natural (como o olho humano).  
2. **Falso Colorido (NIR, Red, Green)** — bandas (5, 4, 3): realça vegetação (aparece em vermelho).  

Índices como o **NDVI (Normalized Difference Vegetation Index)** indicam a densidade de vegetação:
\[
NDVI = \frac{NIR - RED}{NIR + RED}
\]
Valores próximos de +1 → vegetação densa; negativos → solo, rochas ou água.

---

📚 **Referências**
- GONZALEZ, R. C.; WOODS, R. E. *Digital Image Processing*. Pearson, 2018.  
- JENSEN, J. R. *Remote Sensing of the Environment*. Pearson, 2015.  
- ESA Copernicus, *Sentinel-2 User Guide*, 2024.
"""

# =====================================================================
# ==================== CÓDIGO PRÁTICO - EARTHPY =======================
# =====================================================================

import os, glob, re
import numpy as np
import matplotlib.pyplot as plt
import earthpy as et
from earthpy.spatial import stack

plt.rcParams['figure.dpi'] = 120

# =====================================================================
# ======================== CARREGAR DADOS REAIS =======================
# =====================================================================

print("📡 Baixando dataset de exemplo (EarthPy)...")
et.data.get_data('cold-springs-fire')
data_path = os.path.join(et.data.get_data_home(), 'earth-analytics', 'cold-springs-fire')
bands = sorted(glob.glob(os.path.join(data_path, '*band*.tif')))
stack_arr, meta = stack(bands)
bands_arr = np.transpose(stack_arr, (2, 0, 1))

# =====================================================================
# ========================== FUNÇÕES AUXILIARES =======================
# =====================================================================

def normalize_robust(b, p_low=2, p_high=98):
    """Normaliza banda entre 0 e 1, ignorando outliers"""
    b = b.astype('float32')
    lo, hi = np.nanpercentile(b, [p_low, p_high])
    if hi <= lo:
        return np.zeros_like(b)
    return np.clip((b - lo) / (hi - lo), 0, 1)

def to_rgb(bands_arr, order):
    """Cria composição RGB de bandas"""
    h, w = bands_arr.shape[1], bands_arr.shape[2]
    rgb = np.zeros((h, w, 3), dtype='float32')
    for i, idx in enumerate(order):
        rgb[:, :, i] = normalize_robust(bands_arr[idx])
    return np.clip(rgb, 0, 1)

def find_band_index(band_paths, band_number):
    """Encontra o índice da banda pelo número"""
    patterns = [
        rf"b0?{band_number}(?!\d)",
        rf"band0?{band_number}(?!\d)",
        rf"sr_?b0?{band_number}(?!\d)",
        rf"^b0?{band_number}(?!\d)",
        rf"_b0?{band_number}(?!\d)"
    ]
    for i, p in enumerate(band_paths):
        name = os.path.basename(p).lower()
        if any(re.search(pat, name) for pat in patterns):
            return i
    return None

# =====================================================================
# ===================== IDENTIFICAR AS BANDAS =========================
# =====================================================================

b2 = find_band_index(bands, 2)  # Azul
b3 = find_band_index(bands, 3)  # Verde
b4 = find_band_index(bands, 4)  # Vermelho
b5 = find_band_index(bands, 5)  # Infravermelho próximo

out_dir = os.path.join("AC03", "docs", "figuras")
os.makedirs(out_dir, exist_ok=True)

# =====================================================================
# ========================== TRUE COLOR ===============================
# =====================================================================

rgb = to_rgb(bands_arr, (b4, b3, b2))
plt.imshow(rgb)
plt.title("True Color (RGB)")
plt.axis("off")
plt.savefig(os.path.join(out_dir, "true_color_amazonia_2024.png"), bbox_inches="tight")
plt.close()

# =====================================================================
# ======================== FALSO COLORIDO =============================
# =====================================================================

false_rgb = to_rgb(bands_arr, (b5, b4, b3))
plt.imshow(false_rgb)
plt.title("False Color (NIR, Red, Green)")
plt.axis("off")
plt.savefig(os.path.join(out_dir, "false_color_amazonia_2024.png"), bbox_inches="tight")
plt.close()

# =====================================================================
# ============================= NDVI =================================
# =====================================================================

nir = bands_arr[b5].astype("float32")
red = bands_arr[b4].astype("float32")
ndvi = (nir - red) / (nir + red + 1e-10)

plt.imshow(ndvi, cmap="RdYlGn", vmin=-1, vmax=1)
plt.colorbar(label="NDVI")
plt.title("NDVI - Índice de Vegetação")
plt.axis("off")
plt.savefig(os.path.join(out_dir, "ndvi_amazonia_2024.png"), bbox_inches="tight")
plt.close()

print("✅ Imagens reais geradas e salvas em:", out_dir)
