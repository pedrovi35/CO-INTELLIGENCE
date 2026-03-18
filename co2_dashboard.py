"""
CO₂ Global Intelligence Dashboard
Streamlit · Dark Mode · Interactive Map · Country Deep-Dive
"""

import warnings
from typing import Optional
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

warnings.filterwarnings("ignore")

# ── PAGE CONFIG (must be first Streamlit call) ─────────────────────────────────
st.set_page_config(
    page_title="CO₂ Global Intelligence",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CUSTOM CSS ────────────────────────────────────────────────────────────────
st.markdown(
    """
<style>
  /* ── Base ── */
  .stApp {
    background: linear-gradient(160deg, #080d18 0%, #0b1120 60%, #080d18 100%);
  }
  section[data-testid="stSidebar"] {
    background: #090e1a;
    border-right: 1px solid #1b2b42;
  }

  /* ── KPI cards ── */
  .kpi-card {
    background: linear-gradient(145deg, #111827, #162033);
    border: 1px solid #1e304d;
    border-radius: 14px;
    padding: 22px 20px;
    text-align: center;
    box-shadow: 0 4px 24px rgba(0,212,255,.06);
    transition: transform .25s, box-shadow .25s, border-color .25s;
  }
  .kpi-card:hover {
    border-color: #00d4ff;
    box-shadow: 0 6px 32px rgba(0,212,255,.18);
    transform: translateY(-3px);
  }
  .kpi-label {
    color: #506070;
    font-size: .7rem;
    font-weight: 700;
    letter-spacing: 1.6px;
    text-transform: uppercase;
    margin-bottom: 10px;
  }
  .kpi-value {
    color: #00d4ff;
    font-size: 1.75rem;
    font-weight: 800;
    line-height: 1;
  }
  .kpi-sub {
    color: #354555;
    font-size: .68rem;
    margin-top: 6px;
    letter-spacing: .5px;
  }

  /* ── Section label ── */
  .sec-label {
    color: #4a8aaa;
    font-size: .68rem;
    font-weight: 700;
    letter-spacing: 2.2px;
    text-transform: uppercase;
    border-left: 3px solid #00d4ff;
    padding-left: 9px;
    margin-bottom: 6px;
  }

  /* ── Country header ── */
  .country-header {
    background: linear-gradient(145deg, #0c1726, #0f2040);
    border: 1px solid #1a3658;
    border-left: 5px solid #00d4ff;
    border-radius: 14px;
    padding: 26px 32px;
    margin: 20px 0 8px;
    box-shadow: 0 8px 40px rgba(0,212,255,.08);
  }
  .country-name {
    color: #ddeeff;
    font-size: 2rem;
    font-weight: 800;
    margin: 0;
    line-height: 1;
  }
  .country-iso {
    color: #345060;
    font-size: .72rem;
    letter-spacing: 2.5px;
    margin-top: 5px;
  }
  .flag-icon { font-size: 3rem; }

  /* ── Stat badges ── */
  .badges-row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 18px; }
  .badge {
    background: #080e1c;
    border: 1px solid #1a3050;
    border-radius: 10px;
    padding: 10px 18px;
  }
  .badge-label {
    color: #3a5570;
    font-size: .63rem;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    margin-bottom: 3px;
  }
  .badge-value {
    color: #c0d8f0;
    font-size: 1.05rem;
    font-weight: 700;
  }

  /* ── Divider ── */
  .divider { border: none; border-top: 1px solid #121e2e; margin: 18px 0; }

  /* ── Main title ── */
  .main-title {
    background: linear-gradient(90deg, #00d4ff 0%, #3a9fff 40%, #00d4ff 100%);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 2.3rem;
    font-weight: 900;
    letter-spacing: -.5px;
    animation: shine 4s linear infinite;
  }
  @keyframes shine {
    0%   { background-position: 0% center; }
    100% { background-position: 200% center; }
  }
  .main-sub {
    color: #2a4060;
    font-size: .75rem;
    letter-spacing: 2.5px;
    margin-top: 3px;
  }

  /* ── Placeholder ── */
  .placeholder {
    text-align: center;
    padding: 70px 32px;
    border: 2px dashed #141e2e;
    border-radius: 18px;
    margin-top: 28px;
  }

  /* ── Sidebar labels ── */
  .sidebar-section {
    color: #3a5070;
    font-size: .66rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    border-left: 3px solid #1a4060;
    padding-left: 8px;
    margin: 18px 0 6px;
  }

  /* ── Streamlit overrides ── */
  #MainMenu, footer, header { visibility: hidden; }
  .stSelectbox > div > div { background: #0d1624; border-color: #1a2e44; }
  .stSlider > div > div > div > div { background: #00d4ff; }
  [data-testid="stMetricDelta"] svg { display: none; }

  /* ── Scrollbar ── */
  ::-webkit-scrollbar { width: 6px; height: 6px; }
  ::-webkit-scrollbar-track { background: #0b1120; }
  ::-webkit-scrollbar-thumb { background: #1a3050; border-radius: 4px; }
</style>
""",
    unsafe_allow_html=True,
)

# ── PALETTE & CONSTANTS ────────────────────────────────────────────────────────
PAPER_BG = "#0b1120"
PLOT_BG  = "#0b1120"
ACCENT   = "#00d4ff"
PURPLE   = "#a78bfa"
ORANGE   = "#fb923c"
YELLOW   = "#fbbf24"
GREEN    = "#34d399"
RED      = "#f87171"

SOURCE_COLORS = {
    "coal_co2":    "#4a90d9",
    "oil_co2":     "#fb923c",
    "gas_co2":     "#fbbf24",
    "cement_co2":  "#6ee7b7",
}
SOURCE_LABELS = {
    "coal_co2":    "Carvão",
    "oil_co2":     "Petróleo",
    "gas_co2":     "Gás Natural",
    "cement_co2":  "Cimento",
}

BASE_LAYOUT = dict(
    template="plotly_dark",
    paper_bgcolor=PAPER_BG,
    plot_bgcolor=PLOT_BG,
    font=dict(family="Inter, Helvetica, Arial, sans-serif", color="#8aa8c0", size=11),
    margin=dict(l=50, r=20, t=44, b=36),
    hoverlabel=dict(
        bgcolor="#0a1628",
        bordercolor=ACCENT,
        font_color="#ddeeff",
        font_size=13,
        font_family="Inter, Arial, sans-serif",
    ),
    xaxis=dict(gridcolor="#111e2e", linecolor="#111e2e", zeroline=False),
    yaxis=dict(gridcolor="#111e2e", linecolor="#111e2e", zeroline=False),
)

# ── DATA ──────────────────────────────────────────────────────────────────────
@st.cache_data
def load_data() -> pd.DataFrame:
    path = "emissioni-co2-globali-per-paese-1950-2024 4.csv"
    df = pd.read_csv(path)
    df = df[df["iso_code"].notna()].copy()
    num = ["co2", "co2_per_capita", "coal_co2", "oil_co2", "gas_co2", "cement_co2", "consumption_co2"]
    df[num] = df[num].fillna(0)
    return df


@st.cache_data
def build_iso2_map(df: pd.DataFrame) -> dict:
    """Best-effort ISO3 → flag emoji using pycountry if available, else manual map."""
    try:
        import pycountry  # optional dependency

        result = {}
        for iso3 in df["iso_code"].unique():
            try:
                c = pycountry.countries.get(alpha_3=iso3)
                if c and hasattr(c, "alpha_2"):
                    result[iso3] = "".join(
                        chr(0x1F1E6 + ord(ch) - ord("A")) for ch in c.alpha_2.upper()
                    )
            except Exception:
                pass
        return result
    except ImportError:
        # Fallback: manual map of the most common ISO3 codes
        manual = {
            "USA": "🇺🇸", "CHN": "🇨🇳", "IND": "🇮🇳", "RUS": "🇷🇺", "JPN": "🇯🇵",
            "DEU": "🇩🇪", "KOR": "🇰🇷", "CAN": "🇨🇦", "GBR": "🇬🇧", "SAU": "🇸🇦",
            "IRN": "🇮🇷", "AUS": "🇦🇺", "BRA": "🇧🇷", "ZAF": "🇿🇦", "MEX": "🇲🇽",
            "IDN": "🇮🇩", "TUR": "🇹🇷", "POL": "🇵🇱", "NLD": "🇳🇱", "ARG": "🇦🇷",
            "FRA": "🇫🇷", "ITA": "🇮🇹", "ESP": "🇪🇸", "UKR": "🇺🇦", "KAZ": "🇰🇿",
            "THA": "🇹🇭", "VNM": "🇻🇳", "PAK": "🇵🇰", "BGD": "🇧🇩", "EGY": "🇪🇬",
            "NGA": "🇳🇬", "MYS": "🇲🇾", "PHL": "🇵🇭", "COL": "🇨🇴", "CHL": "🇨🇱",
            "PER": "🇵🇪", "VEN": "🇻🇪", "NOR": "🇳🇴", "SWE": "🇸🇪", "FIN": "🇫🇮",
            "DNK": "🇩🇰", "BEL": "🇧🇪", "AUT": "🇦🇹", "CHE": "🇨🇭", "CZE": "🇨🇿",
            "GRC": "🇬🇷", "PRT": "🇵🇹", "HUN": "🇭🇺", "ROU": "🇷🇴", "SGP": "🇸🇬",
            "HKG": "🇭🇰", "TWN": "🇹🇼", "ISR": "🇮🇱", "ARE": "🇦🇪", "KWT": "🇰🇼",
            "QAT": "🇶🇦", "IRQ": "🇮🇶", "DZA": "🇩🇿", "MAR": "🇲🇦", "LBY": "🇱🇾",
        }
        return manual


def flag(iso3: str, iso_map: dict) -> str:
    return iso_map.get(iso3, "🌐")


def fmt_mt(v: float) -> str:
    if v >= 1_000:
        return f"{v/1_000:.2f} Gt"
    return f"{v:.1f} Mt"


df = load_data()
ISO_MAP = build_iso2_map(df)
ALL_YEARS = sorted(df["year"].unique())
ALL_COUNTRIES = sorted(df["country"].unique())
MAX_YEAR = df["year"].max()

# ── SIDEBAR ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
        <div style="text-align:center;padding:4px 0 28px">
          <div style="font-size:2.8rem">🌍</div>
          <div style="color:#00d4ff;font-weight:800;font-size:1.05rem;letter-spacing:1.5px">
            CO₂ INTELLIGENCE
          </div>
          <div style="color:#253545;font-size:.68rem;letter-spacing:3px;margin-top:2px">
            GLOBAL DASHBOARD
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sidebar-section">Período analisado</div>', unsafe_allow_html=True)
    year_range = st.slider(
        "year_range",
        min_value=int(min(ALL_YEARS)),
        max_value=int(max(ALL_YEARS)),
        value=(1990, int(MAX_YEAR)),
        label_visibility="collapsed",
    )

    st.markdown('<div class="sidebar-section">Métrica do mapa</div>', unsafe_allow_html=True)
    METRIC_OPTIONS = {
        "co2": "CO₂ Total (Mt)",
        "co2_per_capita": "Per Capita (t/pessoa)",
        "coal_co2": "Carvão (Mt)",
        "oil_co2": "Petróleo (Mt)",
        "gas_co2": "Gás Natural (Mt)",
        "cement_co2": "Cimento (Mt)",
    }
    metric = st.selectbox(
        "metric",
        list(METRIC_OPTIONS.keys()),
        format_func=lambda k: METRIC_OPTIONS[k],
        label_visibility="collapsed",
    )

    st.markdown('<div class="sidebar-section">Selecionar país</div>', unsafe_allow_html=True)
    sidebar_country = st.selectbox(
        "country",
        ["— Clique no mapa ou selecione —"] + ALL_COUNTRIES,
        label_visibility="collapsed",
    )

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown(
        f"""
        <div style="color:#253545;font-size:.66rem;line-height:1.9;letter-spacing:.4px">
          📊 Fonte: Our World in Data<br>
          📅 Cobertura: 1950 – {MAX_YEAR}<br>
          🌐 Mais de 200 países<br>
          🔢 {len(df):,} registros
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── FILTER DATA FOR MAP ────────────────────────────────────────────────────────
df_period = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]
df_map = (
    df_period.groupby(["country", "iso_code"])
    .agg(
        co2=("co2", "mean"),
        co2_per_capita=("co2_per_capita", "mean"),
        coal_co2=("coal_co2", "mean"),
        oil_co2=("oil_co2", "mean"),
        gas_co2=("gas_co2", "mean"),
        cement_co2=("cement_co2", "mean"),
    )
    .reset_index()
)
df_map["flag_emoji"] = df_map["iso_code"].apply(lambda x: flag(x, ISO_MAP))
df_map["hover_name"] = df_map["flag_emoji"] + "  " + df_map["country"]

# ── HEADER ────────────────────────────────────────────────────────────────────
c_title, _ = st.columns([4, 1])
with c_title:
    st.markdown(
        """
        <div class="main-title">CO₂ Global Intelligence</div>
        <div class="main-sub">EMISSÕES GLOBAIS DE DIÓXIDO DE CARBONO · 1950–2024 · 200+ PAÍSES</div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ── KPI ROW ───────────────────────────────────────────────────────────────────
df_latest = df[df["year"] == MAX_YEAR]
total_period = df_period["co2"].sum()
total_latest = df_latest["co2"].sum()
avg_pc = df_latest["co2_per_capita"].mean()
top_row = df_latest.nlargest(1, "co2").iloc[0]
top_country_name = top_row["country"]
top_flag = flag(top_row["iso_code"], ISO_MAP)
n_years = year_range[1] - year_range[0] + 1

k1, k2, k3, k4 = st.columns(4)
for col, label, value, sub in [
    (k1, "Emissões no Período", fmt_mt(total_period), f"Média: {fmt_mt(total_period/n_years)}/ano"),
    (k2, f"Total em {MAX_YEAR}", fmt_mt(total_latest), "Emissões globais anuais"),
    (k3, f"Per Capita ({MAX_YEAR})", f"{avg_pc:.1f} t", "Média global por pessoa"),
    (k4, f"Maior Emissor ({MAX_YEAR})", f"{top_flag} {top_country_name}", "Ranking CO₂ total"),
]:
    fs = "1.2rem" if col is k4 else "1.75rem"
    with col:
        st.markdown(
            f"""
            <div class="kpi-card">
              <div class="kpi-label">{label}</div>
              <div class="kpi-value" style="font-size:{fs}">{value}</div>
              <div class="kpi-sub">{sub}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── WORLD MAP ─────────────────────────────────────────────────────────────────
st.markdown(
    '<div class="sec-label">MAPA INTERATIVO — Clique em um país para análise detalhada</div>',
    unsafe_allow_html=True,
)

fig_map = px.choropleth(
    df_map,
    locations="iso_code",
    color=metric,
    hover_name="hover_name",
    hover_data={
        "iso_code": False,
        "flag_emoji": False,
        "hover_name": False,
        "co2": ":.1f",
        "co2_per_capita": ":.2f",
        "coal_co2": ":.1f",
        "oil_co2": ":.1f",
        "gas_co2": ":.1f",
        "cement_co2": ":.1f",
    },
    color_continuous_scale=[
        [0.00, "#070c14"],
        [0.10, "#0a1a2e"],
        [0.25, "#0c3060"],
        [0.45, "#0058a0"],
        [0.65, "#0090d0"],
        [0.85, "#00c4f4"],
        [1.00, "#ffffff"],
    ],
    labels={metric: METRIC_OPTIONS[metric]},
    title=f"<b>{METRIC_OPTIONS[metric]}</b>   ·   Média {year_range[0]}–{year_range[1]}",
)

fig_map.update_geos(
    showframe=False,
    showcoastlines=True,
    coastlinecolor="#182a3e",
    showland=True,
    landcolor="#0e1826",
    showocean=True,
    oceancolor="#060c14",
    showlakes=True,
    lakecolor="#070d18",
    showcountries=True,
    countrycolor="#162638",
    bgcolor=PAPER_BG,
    projection_type="natural earth",
)

_map_layout = {k: v for k, v in BASE_LAYOUT.items() if k not in ("xaxis", "yaxis", "margin")}
fig_map.update_layout(
    **_map_layout,
    height=530,
    title_font=dict(size=15, color="#4a8aaa"),
    title_x=0.0,
    margin=dict(l=0, r=0, t=46, b=0),
    coloraxis_colorbar=dict(
        title=dict(text=METRIC_OPTIONS[metric], font=dict(color="#506070", size=11)),
        tickfont=dict(color="#506070"),
        bgcolor=PAPER_BG,
        bordercolor="#1a2e44",
        len=0.72,
        thickness=12,
        x=1.005,
        xanchor="left",
    ),
)

map_event = st.plotly_chart(
    fig_map,
    use_container_width=True,
    on_select="rerun",
    selection_mode=["points"],
    key="world_map",
)

# ── RESOLVE SELECTED COUNTRY ──────────────────────────────────────────────────
chosen_country: Optional[str] = None
chosen_iso: Optional[str] = None

# Priority: map click → sidebar
if map_event and map_event.selection and map_event.selection.points:
    pt = map_event.selection.points[0]
    iso_from_map = (
        pt.get("location")
        or (pt.get("customdata") or [None])[0]
        or pt.get("hovertext", "").split()[0][:3]
    )
    if iso_from_map:
        match = df[df["iso_code"] == iso_from_map]["country"].unique()
        if len(match):
            chosen_country = match[0]
            chosen_iso = iso_from_map

if chosen_country is None and sidebar_country != "— Clique no mapa ou selecione —":
    chosen_country = sidebar_country
    iso_match = df[df["country"] == chosen_country]["iso_code"].unique()
    chosen_iso = iso_match[0] if len(iso_match) else None

# ── COUNTRY DETAIL ────────────────────────────────────────────────────────────
if chosen_country:
    df_c = df[df["country"] == chosen_country].sort_values("year")
    flag_e = flag(chosen_iso, ISO_MAP) if chosen_iso else "🌐"

    # Key stats
    row_last = df_c[df_c["year"] == df_c["year"].max()].iloc[0]
    latest_co2  = row_last["co2"]
    latest_pc   = row_last["co2_per_capita"]
    peak_co2    = df_c["co2"].max()
    peak_year   = int(df_c.loc[df_c["co2"].idxmax(), "year"])
    total_acc   = df_c["co2"].sum()
    last2 = df_c["co2"].tail(2).values
    yoy = ((last2[-1] - last2[-2]) / last2[-2] * 100) if len(last2) == 2 and last2[-2] != 0 else 0
    yoy_col = RED if yoy > 0 else GREEN
    yoy_sym = "▲" if yoy > 0 else "▼"

    # Country header
    st.markdown(
        f"""
        <div class="country-header">
          <div style="display:flex;align-items:center;gap:18px">
            <span class="flag-icon">{flag_e}</span>
            <div>
              <div class="country-name">{chosen_country}</div>
              <div class="country-iso">{chosen_iso or ''}  ·  ANÁLISE DETALHADA DE EMISSÕES</div>
            </div>
          </div>
          <div class="badges-row">
            <div class="badge">
              <div class="badge-label">CO₂ Último Ano</div>
              <div class="badge-value">{fmt_mt(latest_co2)}</div>
            </div>
            <div class="badge">
              <div class="badge-label">Per Capita</div>
              <div class="badge-value">{latest_pc:.2f} t/pessoa</div>
            </div>
            <div class="badge">
              <div class="badge-label">Pico Histórico</div>
              <div class="badge-value">{fmt_mt(peak_co2)} <span style="color:#506070;font-size:.8em">({peak_year})</span></div>
            </div>
            <div class="badge">
              <div class="badge-label">Total Acumulado</div>
              <div class="badge-value">{fmt_mt(total_acc)}</div>
            </div>
            <div class="badge">
              <div class="badge-label">Variação Anual</div>
              <div class="badge-value" style="color:{yoy_col}">{yoy_sym} {abs(yoy):.1f}%</div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Row 1: Total CO2 + Per Capita ─────────────────────────────────────────
    c1, c2 = st.columns(2)

    with c1:
        st.markdown('<div class="sec-label">Emissões Totais de CO₂</div>', unsafe_allow_html=True)
        fig_t = go.Figure()
        fig_t.add_trace(
            go.Scatter(
                x=df_c["year"], y=df_c["co2"],
                mode="lines",
                line=dict(color=ACCENT, width=2.5),
                fill="tozeroy",
                fillcolor="rgba(0,212,255,0.06)",
                name="CO₂",
                hovertemplate="%{x}: <b>%{y:.2f} Mt</b><extra></extra>",
            )
        )
        fig_t.add_trace(
            go.Scatter(
                x=[peak_year], y=[peak_co2],
                mode="markers+text",
                marker=dict(size=11, color=YELLOW, symbol="star"),
                text=[f"  Pico {peak_year}"],
                textposition="middle right",
                textfont=dict(color=YELLOW, size=10),
                name="Pico",
                hovertemplate=f"Pico: {peak_year}<br>{fmt_mt(peak_co2)}<extra></extra>",
            )
        )
        fig_t.update_layout(**BASE_LAYOUT, height=310, showlegend=False,
                            yaxis_title="Mt CO₂", xaxis_title="")
        st.plotly_chart(fig_t, use_container_width=True)

    with c2:
        st.markdown('<div class="sec-label">CO₂ Per Capita</div>', unsafe_allow_html=True)
        fig_pc = go.Figure()
        fig_pc.add_trace(
            go.Scatter(
                x=df_c["year"], y=df_c["co2_per_capita"],
                mode="lines",
                line=dict(color=PURPLE, width=2.5),
                fill="tozeroy",
                fillcolor="rgba(167,139,250,0.06)",
                hovertemplate="%{x}: <b>%{y:.3f} t/pessoa</b><extra></extra>",
            )
        )
        fig_pc.update_layout(**BASE_LAYOUT, height=310, showlegend=False,
                             yaxis_title="t CO₂ / pessoa", xaxis_title="")
        st.plotly_chart(fig_pc, use_container_width=True)

    # ── Row 2: Source area + Donut ────────────────────────────────────────────
    c3, c4 = st.columns([3, 2])

    with c3:
        st.markdown('<div class="sec-label">Composição por Fonte de Emissão</div>', unsafe_allow_html=True)
        sources = list(SOURCE_COLORS)
        fig_src = go.Figure()
        for s in sources:
            fig_src.add_trace(
                go.Scatter(
                    x=df_c["year"], y=df_c[s],
                    mode="lines",
                    stackgroup="one",
                    name=SOURCE_LABELS[s],
                    line=dict(width=0),
                    fillcolor=SOURCE_COLORS[s],
                    hovertemplate=f"{SOURCE_LABELS[s]}: %{{y:.1f}} Mt<extra></extra>",
                )
            )
        fig_src.update_layout(
            **BASE_LAYOUT, height=310,
            legend=dict(orientation="h", y=-0.15, x=0, font_size=10),
            yaxis_title="Mt CO₂", xaxis_title="",
        )
        st.plotly_chart(fig_src, use_container_width=True)

    with c4:
        st.markdown(f'<div class="sec-label">Distribuição em {int(df_c["year"].max())}</div>', unsafe_allow_html=True)
        last_row_c = df_c.iloc[-1]
        pie_v = [last_row_c[s] for s in sources]
        pie_l = [SOURCE_LABELS[s] for s in sources]
        pie_c = list(SOURCE_COLORS.values())
        fig_pie = go.Figure(
            go.Pie(
                labels=pie_l, values=pie_v,
                hole=0.58,
                marker=dict(colors=pie_c, line=dict(color=PAPER_BG, width=2)),
                textinfo="percent+label",
                textfont=dict(size=10, color="#c0d8f0"),
                hovertemplate="%{label}: <b>%{value:.1f} Mt</b> (%{percent})<extra></extra>",
            )
        )
        fig_pie.add_annotation(
            text=f"<b>{fmt_mt(sum(pie_v))}</b>",
            x=0.5, y=0.5, font_size=15, font_color=ACCENT, showarrow=False,
        )
        fig_pie.update_layout(
            **{k: v for k, v in BASE_LAYOUT.items() if k not in ("xaxis", "yaxis", "margin")},
            height=310, showlegend=False,
            margin=dict(l=16, r=16, t=44, b=16),
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    # ── Row 3: YoY growth + Global rank ──────────────────────────────────────
    c5, c6 = st.columns(2)

    with c5:
        st.markdown('<div class="sec-label">Taxa de Crescimento Anual (%)</div>', unsafe_allow_html=True)
        df_g = df_c.copy()
        df_g["growth"] = df_g["co2"].pct_change() * 100
        df_g = df_g.dropna(subset=["growth"])
        bar_cols = [RED if v > 0 else GREEN for v in df_g["growth"]]
        fig_gr = go.Figure(
            go.Bar(
                x=df_g["year"], y=df_g["growth"],
                marker_color=bar_cols,
                hovertemplate="%{x}: <b>%{y:.1f}%</b><extra></extra>",
            )
        )
        fig_gr.add_hline(y=0, line_color="#1e3050", line_width=1)
        fig_gr.update_layout(**BASE_LAYOUT, height=290, showlegend=False,
                             yaxis_title="Variação anual (%)", xaxis_title="")
        st.plotly_chart(fig_gr, use_container_width=True)

    with c6:
        st.markdown('<div class="sec-label">Posição no Ranking Global (CO₂ Total)</div>', unsafe_allow_html=True)
        ranks = []
        for yr in sorted(df["year"].unique()):
            yr_df = df[df["year"] == yr].sort_values("co2", ascending=False).reset_index(drop=True)
            yr_df.index += 1
            hit = yr_df[yr_df["country"] == chosen_country]
            if not hit.empty:
                ranks.append({"year": yr, "rank": hit.index[0]})
        df_rank = pd.DataFrame(ranks)
        fig_rank = go.Figure(
            go.Scatter(
                x=df_rank["year"], y=df_rank["rank"],
                mode="lines",
                line=dict(color=YELLOW, width=2.2),
                fill="tozeroy",
                fillcolor="rgba(251,191,36,0.05)",
                hovertemplate="%{x}: <b>%{y}º lugar</b><extra></extra>",
            )
        )
        fig_rank.update_yaxes(autorange="reversed")
        fig_rank.update_layout(**BASE_LAYOUT, height=290, showlegend=False,
                               yaxis_title="Posição (1 = maior emissor)", xaxis_title="")
        st.plotly_chart(fig_rank, use_container_width=True)

    # ── Data table ────────────────────────────────────────────────────────────
    with st.expander("📋  Tabela de Dados Completa", expanded=False):
        cols_show = ["year", "co2", "co2_per_capita", "coal_co2", "oil_co2", "gas_co2", "cement_co2"]
        rename = {
            "year": "Ano",
            "co2": "CO₂ Total (Mt)",
            "co2_per_capita": "Per Capita (t)",
            "coal_co2": "Carvão (Mt)",
            "oil_co2": "Petróleo (Mt)",
            "gas_co2": "Gás (Mt)",
            "cement_co2": "Cimento (Mt)",
        }
        df_show = df_c[cols_show].sort_values("year", ascending=False).rename(columns=rename)
        fmt = {c: "{:.2f}" for c in df_show.columns if c != "Ano"}
        st.dataframe(
            df_show.style.format(fmt).background_gradient(subset=["CO₂ Total (Mt)"], cmap="Blues"),
            use_container_width=True,
            height=360,
        )

else:
    # Placeholder when no country selected
    st.markdown(
        """
        <div class="placeholder">
          <div style="font-size:3.5rem">🗺️</div>
          <div style="color:#2a4060;font-size:1.1rem;font-weight:700;margin-top:14px">
            Nenhum país selecionado
          </div>
          <div style="color:#1a2e3e;font-size:.82rem;margin-top:8px">
            Clique em qualquer país no mapa interativo acima<br>
            ou utilize o seletor na barra lateral
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("<hr class='divider'>", unsafe_allow_html=True)
st.markdown(
    """
    <div style="text-align:center;color:#1e2e3e;font-size:.65rem;letter-spacing:1.5px;padding:6px 0">
      CO₂ GLOBAL INTELLIGENCE &nbsp;·&nbsp; DADOS: OUR WORLD IN DATA
      &nbsp;·&nbsp; COBERTURA: 1950–2024
    </div>
    """,
    unsafe_allow_html=True,
)
