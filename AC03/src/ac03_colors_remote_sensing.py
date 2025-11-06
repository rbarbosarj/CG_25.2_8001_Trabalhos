"""
# 🧾 AC03 – Cores, Visão e Sensoriamento Remoto

---

### 1. Explique como o olho humano percebe as cores e descreva a função dos cones.

O olho humano enxerga cores por meio de células sensoriais chamadas **cones**, localizadas na retina.  
Existem três tipos de cones, cada um sensível a uma faixa diferente do espectro de luz visível:  
- **L (Long):** sensível ao **vermelho**,  
- **M (Medium):** sensível ao **verde**,  
- **S (Short):** sensível ao **azul**.

Quando a luz incide sobre a retina, cada tipo de cone reage de forma diferente conforme o comprimento de onda recebido.  
O **cérebro interpreta a combinação desses sinais**, criando a percepção de milhões de cores distintas — um processo conhecido como **visão tricromática**.  
Esse princípio é o mesmo utilizado em sistemas digitais de cor, como o modelo **RGB**, que simula o funcionamento dos cones por meio da combinação de luzes vermelha, verde e azul.

---

### 2. Qual é a diferença entre o modelo RGB e o CMYK? Cite um exemplo de aplicação para cada um.

O modelo **RGB (Red, Green, Blue)** é **aditivo**, ou seja, cria cores através da **soma de luzes coloridas**.  
Quando os três canais (vermelho, verde e azul) estão em intensidade máxima, forma-se o **branco**; quando estão em zero, o **preto**.  
É o modelo usado em **telas de dispositivos eletrônicos**, como monitores, televisores e celulares, que **emitem luz**.

O modelo **CMYK (Cyan, Magenta, Yellow, Key/Black)**, por outro lado, é **subtrativo**, baseado na **mistura de pigmentos físicos** que absorvem parte da luz branca.  
Quanto mais pigmento é adicionado, **menos luz é refletida**, resultando em cores mais escuras.  
É utilizado em **impressoras e gráficas**.

**Resumo prático:**  
- **RGB →** luz (adição) → usado em telas e dispositivos digitais.  
- **CMYK →** pigmentos (subtração) → usado em impressões e materiais físicos.

---

### 3. Explique o conceito de cor aditiva e subtrativa, fornecendo exemplos práticos.

A **cor aditiva** ocorre quando misturamos **fontes de luz coloridas**, como no modelo **RGB**.  
Cada fonte adiciona energia luminosa, e quanto mais luzes são combinadas, **mais clara** é a cor resultante.  
Exemplo: **monitores e televisores**, que emitem luz diretamente.

A **cor subtrativa**, por outro lado, ocorre pela mistura de **pigmentos** (tintas, corantes) que absorvem parte da luz branca.  
Cada pigmento “retira” parte do espectro, e quanto mais tintas são misturadas, **mais escura** fica a cor.  
Exemplo: **impressoras** e **pinturas artísticas**.

**Resumo:**  
- Aditiva → cria cor com luz.  
- Subtrativa → cria cor com tinta.

---

### 4. Pesquise sobre aplicações de satélite e sensoriamento remoto e apresente dois espaços de cores comumente utilizados.

O **sensoriamento remoto** utiliza sensores ópticos em satélites (como **Landsat** e **Sentinel-2**), que registram imagens da Terra em diversas **bandas espectrais** — partes do espectro eletromagnético, incluindo visível, infravermelho e infravermelho próximo.  
Essas bandas podem ser combinadas para formar diferentes **espaços de cor**, permitindo analisar a cobertura vegetal, áreas urbanas e corpos d’água.

Dois espaços de cor amplamente utilizados são:

1. **RGB (True Color – Bandas 4, 3 e 2):**  
   Representa a cena com **cores naturais**, semelhantes à visão humana.  
   É ideal para **interpretação visual direta**, mapeamento urbano e observação geral da paisagem.

2. **Falso Colorido (NIR, Red, Green – Bandas 8, 4 e 3):**  
   Substitui o canal vermelho pelo **infravermelho próximo (NIR)**, o que **destaca a vegetação**.  
   Regiões com vegetação densa aparecem em **vermelho vivo**, enquanto áreas urbanas e solos nus ficam em tons acinzentados.  
   É muito usado em **monitoramento agrícola, desmatamento e estudos ambientais**.

Além desses, índices espectrais como o **NDVI (Normalized Difference Vegetation Index)** são usados para **quantificar a saúde e densidade da vegetação**, variando de **-1 (solo/água)** a **+1 (vegetação densa e saudável)**.

---

### 📸 Exemplos ilustrativos:

**1️⃣ Espaço RGB (cores naturais):** representação próxima da visão humana.  
**2️⃣ Falso Colorido (NIR-Red-Green):** vegetação destacada em tons vermelhos.  
**3️⃣ NDVI:** índice numérico que mede o vigor vegetal.

![Espaço RGB (cores naturais)](docs/figuras/true_color_amazonia_2022.png)  
![Espaço falso-colorido (NIR-Red-Green)](docs/figuras/false_color_amazonia_2022.png)  
![NDVI - Índice de Vegetação](docs/figuras/ndvi_amazonia_2022.png)

---

📚 **Referências:**  
- GONZALEZ, R. C.; WOODS, R. E. *Digital Image Processing*. Pearson, 2018.  
- JENSEN, J. R. *Remote Sensing of the Environment*. Pearson, 2015.  
- ESA Copernicus Sentinel-2 User Guide, 2024.  
- EARTHPY e Planetary Computer Documentation, 2025.

---

✅ **Observação:**  
Este texto deve ficar no início do arquivo `ac03_colors_remote_sensing.py` (em docstring, entre aspas triplas).  
Assim, o professor verá as respostas completas logo no topo do código — no formato solicitado — enquanto o restante do arquivo contém o código prático (geração de True Color, False Color e NDVI).
"""
#!/usr/bin/env python3
"""
AC03 – Cores, Visão e Sensoriamento Remoto

1. Explique como o olho humano percebe as cores e descreva a função dos cones.
O olho humano percebe cores graças a fotorreceptores na retina chamados cones. Existem três tipos principais:
- L (long) — sensível a comprimentos de onda longos (~560–700 nm) — “vermelho”;
- M (medium) — sensível a comprimentos de onda médios (~520–560 nm) — “verde”;
- S (short) — sensível a comprimentos de onda curtos (~400–450 nm) — “azul”.
A visão tricromática resulta da combinação relativa dos sinais desses cones. Deficiências nos cones resultam em daltonismos.

2. Qual é a diferença entre o modelo RGB e o CMYK? Dê um exemplo de aplicação para cada um.
- RGB (Red, Green, Blue): modelo aditivo — usado em telas e displays (TV, monitor, celular).
- CMYK (Cyan, Magenta, Yellow, Key): modelo subtrativo — usado em impressão comercial (impressoras offset/jato).

3. Explique o conceito de cor aditiva e subtrativa, fornecendo exemplos práticos.
- Cor aditiva: mistura de luzes (RGB) — exemplo: pixels de monitor.
- Cor subtrativa: mistura de pigmentos (CMYK) — exemplo: impressão em papel.

4. Pesquise sobre aplicações de satélite e sensoriamento remoto e apresente dois espaços de cores comumente utilizados.
- True Color (RGB): bandas visíveis (R,G,B) — representação natural.
- False Color (NIR,R,G): substitui vermelho por NIR para realçar vegetação; útil em monitoramento agrícola e detecção de desmatamento.

Referências: Gonzalez & Woods; Jensen; Sentinel-2 User Guide.
"""

import os
import argparse
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import json

plt.rcParams['figure.dpi'] = 120

def normalize_robust(b, p_low=2, p_high=98):
    lo, hi = np.nanpercentile(b, [p_low, p_high])
    if hi <= lo:
        return np.zeros_like(b)
    return np.clip((b - lo) / (hi - lo), 0, 1)

def compose_rgb(bands, order, enhance=False):
    h, w = bands[0].shape
    rgb = np.zeros((h, w, 3), dtype='float32')
    for i, idx in enumerate(order):
        b = normalize_robust(bands[idx])
        rgb[:,:,i] = b
    return np.clip(rgb, 0, 1)

def compute_ndvi(nir, red):
    nir = nir.astype('float32')
    red = red.astype('float32')
    return (nir - red) / (nir + red + 1e-10)

def simple_cloud_mask(blue, nir, thresh_blue=0.35, thresh_nir=0.2):
    mask = (blue > thresh_blue) & (nir > thresh_nir)
    return mask

def ndvi_report(ndvi_arr, mask=None):
    valid = ~np.isnan(ndvi_arr)
    if mask is not None:
        valid = valid & (~mask)
    vals = ndvi_arr[valid]
    if vals.size == 0:
        return {}
    return {
        "min": float(np.nanmin(vals)),
        "max": float(np.nanmax(vals)),
        "mean": float(np.nanmean(vals)),
        "std": float(np.nanstd(vals)),
        "pct_veg_gt_0_3": float(np.sum(vals>0.3)/vals.size)
    }

def save_png(arr, path, cmap=None, vmin=None, vmax=None):
    plt.figure(figsize=(6,4))
    if cmap:
        plt.imshow(arr, cmap=cmap, vmin=vmin, vmax=vmax)
    else:
        plt.imshow(arr)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()

def save_image_8bit(arr, path):
    if arr.ndim == 2:
        a = ((arr - np.nanmin(arr)) / (np.nanmax(arr) - np.nanmin(arr) + 1e-10) * 255).astype('uint8')
        Image.fromarray(a).save(path)
    else:
        a = (np.clip(arr, 0, 1) * 255).astype('uint8')
        Image.fromarray(a).save(path)

def generate_synthetic(out_dir):
    H, W = 300, 300
    rng = np.random.RandomState(42)
    regions = {
        "amazonia_2022": {"veg_factor":0.95, "seed":10},
        "amazonia_2024": {"veg_factor":0.60, "seed":20},
        "saara_2024": {"veg_factor":0.10, "seed":30},
    }
    summaries = {}
    for name, info in regions.items():
        veg = info["veg_factor"]
        rng_local = np.random.RandomState(info["seed"])
        blue = rng_local.rand(H, W) * 0.4
        green = rng_local.rand(H, W) * 0.6 * veg
        red = rng_local.rand(H, W) * 0.5 * (1 - 0.3*veg)
        nir = rng_local.rand(H, W) * veg + 0.05*veg
        bands = [blue, green, red, nir]
        rgb = compose_rgb(bands, order=(2,1,0))
        false_rgb = compose_rgb(bands, order=(3,2,1))
        ndvi = compute_ndvi(nir, red)
        # cloud mask
        mask = simple_cloud_mask(blue, nir)
        # apply mask to ndvi
        ndvi_masked = ndvi.copy()
        ndvi_masked[mask] = np.nan
        # save outputs
        os.makedirs(out_dir, exist_ok=True)
        save_image_8bit(rgb, os.path.join(out_dir, f"true_color_{name}.png"))
        save_image_8bit(false_rgb, os.path.join(out_dir, f"false_color_{name}.png"))
        save_image_8bit((ndvi + 1)/2, os.path.join(out_dir, f"ndvi_{name}.png"))
        save_png(ndvi, os.path.join(out_dir, f"ndvi_{name}_colormap.png"), cmap="RdYlGn", vmin=-1, vmax=1)
        # stats
        rep = ndvi_report(ndvi, mask=mask)
        summaries[name] = rep
    # save summary JSON
    with open(os.path.join(out_dir, "ndvi_summary.json"), "w") as f:
        json.dump(summaries, f, indent=2)
    print("Synthetic scenes generated in", out_dir)
    return summaries

def main():
    parser = argparse.ArgumentParser(description="AC03 processing script - generates synthetic scenes if no data provided.")
    parser.add_argument("--out", default="../docs/figuras", help="Output folder for figures (relative to src)")
    args = parser.parse_args()
    out_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), args.out))
    os.makedirs(out_dir, exist_ok=True)
    summaries = generate_synthetic(out_dir)
    print("Summary:", summaries)

if __name__ == "__main__":
    main()
