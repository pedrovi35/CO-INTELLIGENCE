<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Inter&weight=800&size=32&pause=1000&color=00D4FF&center=true&vCenter=true&width=600&lines=🌍+CO₂+Global+Intelligence;Dashboard+Interativo;Análise+1950–2024" alt="Typing SVG" />

<br/>

![Python](https://img.shields.io/badge/Python-3.9+-0d1117?style=for-the-badge&logo=python&logoColor=00d4ff&labelColor=0d1117)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-0d1117?style=for-the-badge&logo=streamlit&logoColor=FF4B4B&labelColor=0d1117)
![Plotly](https://img.shields.io/badge/Plotly-5.18+-0d1117?style=for-the-badge&logo=plotly&logoColor=636EFA&labelColor=0d1117)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-0d1117?style=for-the-badge&logo=pandas&logoColor=white&labelColor=0d1117)
![License](https://img.shields.io/badge/Licença-MIT-0d1117?style=for-the-badge&logoColor=white&labelColor=0d1117)

<br/>

> **Dashboard profissional para análise de emissões globais de CO₂ entre 1950 e 2024, com mapa interativo dark mode, gráficos por país e análise detalhada por fonte de emissão.**

<br/>

---

</div>

## ✨ Funcionalidades

<table>
<tr>
<td width="50%">

### 🗺️ Mapa Interativo
- Choropleth global em **dark mode**
- Bandeiras de cada país integradas
- Clique em qualquer país para análise completa
- Métricas customizáveis (CO₂ total, per capita, carvão, petróleo, gás, cimento)
- Escala de cores de alto contraste

</td>
<td width="50%">

### 📊 Análise por País
- Header com bandeira + estatísticas principais
- CO₂ total com marcação do pico histórico
- CO₂ per capita ao longo do tempo
- Composição por fonte (área empilhada + donut)
- Taxa de crescimento anual
- Ranking histórico global

</td>
</tr>
<tr>
<td width="50%">

### 🎛️ Filtros Dinâmicos
- Período personalizado via slider (1950–2024)
- Troca de métrica reflete no mapa em tempo real
- Seleção de país via mapa ou barra lateral

</td>
<td width="50%">

### 📋 Dados Brutos
- Tabela completa por país com gradient de cor
- Valores por fonte: carvão, petróleo, gás, cimento
- Ordenação por ano descendente

</td>
</tr>
</table>

---

## 🖥️ Interface

```
┌─────────────────────────────────────────────────────────────────┐
│  🌍 CO₂ INTELLIGENCE          [Período] [Métrica] [País]        │ ← Sidebar
├─────────────────────────────────────────────────────────────────┤
│  [ Emissões Período ]  [ Total 2024 ]  [ Per Capita ]  [ Top ]  │ ← KPI Cards
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│              🗺️  MAPA INTERATIVO GLOBAL (dark)                  │ ← Mapa
│                                                                  │
├─────────────────────────────────────────────────────────────────┤
│  🇧🇷 Brasil  ·  BRA  ·  CO₂: 498 Mt  ·  Per Capita: 2.3 t     │ ← Header País
├──────────────────────────┬──────────────────────────────────────┤
│  📈 CO₂ Total            │  📈 CO₂ Per Capita                   │
├──────────────────────────┴──────────────────────────────────────┤
│  📊 Composição por Fonte (área)   │  🍩 Donut Último Ano        │
├───────────────────────────────────┴─────────────────────────────┤
│  📉 Crescimento Anual (%)         │  🏆 Ranking Global          │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Como Executar

### Pré-requisitos

- Python **3.9+**
- pip

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/co2-dashboard.git
cd co2-dashboard

# Instale as dependências
pip install -r requirements.txt
```

### Executar

```bash
streamlit run co2_dashboard.py
```

Acesse em: **http://localhost:8501**

---

## 📁 Estrutura do Projeto

```
co2/
├── 📄 co2_dashboard.py                          # App principal (Streamlit)
├── 📓 analise_co2_global.ipynb                  # Análise exploratória (Jupyter)
├── 📊 emissioni-co2-globali-per-paese-1950-2024.csv  # Dataset
├── 📋 requirements.txt                          # Dependências
└── 📖 README.md                                 # Este arquivo
```

---

## 📦 Dependências

| Biblioteca | Versão mínima | Uso |
|---|---|---|
| `streamlit` | 1.35.0 | Interface web |
| `plotly` | 5.18.0 | Gráficos interativos e mapa |
| `pandas` | 2.0.0 | Manipulação de dados |
| `numpy` | 1.24.0 | Operações numéricas |
| `pycountry` | 22.3.5 | Conversão ISO → bandeira |

---

## 📈 Sobre o Dataset

| Atributo | Detalhe |
|---|---|
| **Fonte** | Our World in Data |
| **Período** | 1950 – 2024 |
| **Cobertura** | 200+ países |
| **Colunas** | `country`, `year`, `iso_code`, `co2`, `co2_per_capita`, `coal_co2`, `oil_co2`, `gas_co2`, `cement_co2`, `consumption_co2` |
| **Unidade** | Megatoneladas de CO₂ (Mt) |

---

## 👥 Colaboradores

<div align="center">

<table>
<tr>
<td align="center" width="200px">
  <img src="https://github.com/JefersonVSJr.png" width="90px" style="border-radius:50%;border:3px solid #00d4ff"/><br/>
  <b>Jeferson</b><br/>
  <sub><a href="https://github.com/JefersonVSJr">@JefersonVSJr</a></sub>
</td>
<td align="center" width="200px">
  <img src="https://github.com/Pedrovi35.png" width="90px" style="border-radius:50%;border:3px solid #00d4ff"/><br/>
  <b>Pedro Victor</b><br/>
  <sub><a href="https://github.com/Pedrovi35">@Pedrovi35</a></sub>
</td>
</tr>
</table>

</div>

---

## 📄 Licença

Distribuído sob a licença **MIT**. Consulte o arquivo `LICENSE` para mais informações.

---

<div align="center">

Feito por **JefersonVSJr** & **Pedrovi35**

</div>
