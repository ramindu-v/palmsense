"""ui.py - PalmSense design system. "Instrument" UI: precision biometric console, top navigation, signal-red accent."""
from __future__ import annotations

import html
import streamlit as st

LIGHT_VARS = """
  color-scheme: light;
  --ps-bg: #F4F4F1; --ps-sidebar: #FBFBF9; --ps-surface: #FFFFFF; --ps-surface-2: #FAFAF8; --ps-sunken: #F0F0EC;
  --ps-border: #E2E2DC; --ps-border-strong: #CFCFC8; --ps-tick: #A6A69E;
  --ps-text: #0E0E10; --ps-text-soft: #36363B; --ps-muted: #77777E;
  --ps-accent: #E8371E; --ps-accent-solid: #E8371E; --ps-accent-hover: #C92C15; --ps-accent-fg: #FFFFFF; --ps-accent-soft: rgba(232, 55, 30, 0.08);
  --ps-signal: #E8371E; --ps-signal-hover: #C92C15; --ps-signal-soft: rgba(232, 55, 30, 0.12);
  --ps-ok: #1E9E5A; --ps-warn: #B9770E; --ps-danger: #E8371E;
  --ps-ok-bg: rgba(30, 158, 90, 0.08); --ps-warn-bg: rgba(185, 119, 14, 0.08); --ps-danger-bg: rgba(232, 55, 30, 0.07);
  --ps-shadow: none; --ps-scroll: #CFCFC8;
  --ps-grid: rgba(0, 0, 0, 0.035); --ps-dot: rgba(0, 0, 0, 0.07); --ps-hatch: rgba(0, 0, 0, 0.03);
  --ps-header: rgba(244, 244, 241, 0.82); --ps-scan-bg: #FBFBF9;
  --ps-ridge: #C9C9C2; --ps-ridge-strong: #A6A69E;
"""

DARK_VARS = """
  color-scheme: dark;
  --ps-bg: #0A0A0B; --ps-sidebar: #0D0D0F; --ps-surface: #111113; --ps-surface-2: #161619; --ps-sunken: #0C0C0E;
  --ps-border: #1F1F23; --ps-border-strong: #2C2C31; --ps-tick: #4A4A52;
  --ps-text: #F2F2F0; --ps-text-soft: #C9C9C4; --ps-muted: #7D7D85;
  --ps-accent: #FF4930; --ps-accent-solid: #FF4930; --ps-accent-hover: #FF6A55; --ps-accent-fg: #FFFFFF; --ps-accent-soft: rgba(255, 73, 48, 0.12);
  --ps-signal: #FF4930; --ps-signal-hover: #FF6A55; --ps-signal-soft: rgba(255, 73, 48, 0.16);
  --ps-ok: #3DDC84; --ps-warn: #F5B83D; --ps-danger: #FF4930;
  --ps-ok-bg: rgba(61, 220, 132, 0.10); --ps-warn-bg: rgba(245, 184, 61, 0.10); --ps-danger-bg: rgba(255, 73, 48, 0.10);
  --ps-shadow: none; --ps-scroll: #2C2C31;
  --ps-grid: rgba(255, 255, 255, 0.028); --ps-dot: rgba(255, 255, 255, 0.07); --ps-hatch: rgba(255, 255, 255, 0.025);
  --ps-header: rgba(10, 10, 11, 0.78); --ps-scan-bg: #0C0C0E;
  --ps-ridge: #3A3A41; --ps-ridge-strong: #55555E;
"""

BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Space+Grotesk:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Noto+Sans+Sinhala:wght@400;500;600&family=Noto+Sans+Tamil:wght@400;500;600&display=swap');

:root {
  --ps-font-sans: 'IBM Plex Sans', 'Noto Sans Sinhala', 'Noto Sans Tamil', system-ui, -apple-system, 'Segoe UI', sans-serif;
  --ps-font-mono: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
  --ps-radius: 8px;
  --ps-radius-sm: 6px;
  --ps-gutter: clamp(0.9rem, 2.4vw, 2.5rem);
}

/* ============ 1. TYPOGRAPHY & CANVAS ============ */
html, body, [data-testid="stAppViewContainer"], [data-testid="stSidebar"],
.stMarkdown, .stText, p, label, a, li, td, th, button, input, textarea, select,
[data-testid="stCaptionContainer"], [data-baseweb="tab"], [data-baseweb="select"],
[data-baseweb="input"], [data-baseweb="textarea"], [data-testid="stDataFrame"],
h1, h2, h3, h4, h5, h6 {
  font-family: var(--ps-font-sans) !important;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}
h1, h2, h3, h4 { letter-spacing: -0.012em !important; font-weight: 600 !important; }

[data-testid="stIconMaterial"], .material-icons, .material-symbols-rounded,
span[class*="material-symbols"] {
  font-family: 'Material Symbols Rounded', 'Material Icons' !important;
}
code, pre, kbd, samp, .ps-mono, .stCode, [data-testid="stCode"], [data-testid="stCode"] *,
[data-testid="stMetricValue"] {
  font-family: var(--ps-font-mono) !important;
}

[data-testid="stAppDeployButton"], .stAppDeployButton, #MainMenu, footer { display: none !important; }
[data-testid="stHeader"] { background: transparent !important; height: 2.75rem !important; }
[data-testid="stHeader"] button, [data-testid="stSidebarCollapseButton"] button, [data-testid="stExpandSidebarButton"] {
  color: var(--ps-text-soft) !important;
}

[data-testid="stAppViewContainer"] {
  background: var(--ps-bg) !important;
  color: var(--ps-text) !important;
}
html { scroll-behavior: smooth; }
::selection { background: var(--ps-accent-soft); }
*:focus-visible { outline: 2px solid var(--ps-accent) !important; outline-offset: 2px !important; }
* { scrollbar-width: thin; scrollbar-color: var(--ps-scroll) transparent; }
::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-thumb { background: var(--ps-scroll); border-radius: 8px; }

/* ============ 2. GRID ============ */
.block-container {
  padding-top: 1.5rem !important;
  padding-bottom: 4rem !important;
  padding-left: var(--ps-gutter) !important;
  padding-right: var(--ps-gutter) !important;
  max-width: 1200px !important;
}
[data-testid="stHorizontalBlock"] { align-items: stretch !important; gap: clamp(0.75rem, 1.4vw, 1.25rem) !important; }
[data-testid="stColumn"], [data-testid="column"] { display: flex !important; flex-direction: column !important; min-width: 0 !important; }
[data-testid="stColumn"] > [data-testid="stVerticalBlock"] { flex: 1 1 auto; }

[data-testid="stElementContainer"]:has(.ps-card),
[data-testid="stElementContainer"]:has(.ps-stat),
[data-testid="stElementContainer"]:has(.ps-card) [data-testid="stMarkdown"],
[data-testid="stElementContainer"]:has(.ps-stat) [data-testid="stMarkdown"],
[data-testid="stElementContainer"]:has(.ps-card) [data-testid="stMarkdownContainer"],
[data-testid="stElementContainer"]:has(.ps-stat) [data-testid="stMarkdownContainer"] {
  flex: 1 1 auto; height: 100%;
}

[data-testid="stAppViewContainer"] p, [data-testid="stAppViewContainer"] li {
  color: var(--ps-text-soft); line-height: 1.6; font-size: 0.925rem;
}
[data-testid="stAppViewContainer"] h1, [data-testid="stAppViewContainer"] h2,
[data-testid="stAppViewContainer"] h3, [data-testid="stAppViewContainer"] h4,
[data-testid="stAppViewContainer"] label, [data-testid="stWidgetLabel"] p { color: var(--ps-text) !important; }
[data-testid="stWidgetLabel"] p { font-size: 0.85rem !important; font-weight: 500 !important; }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p { color: var(--ps-muted) !important; font-size: 0.82rem !important; }

/* ============ 3. SIDEBAR ============ */
[data-testid="stSidebar"] { background: var(--ps-sidebar) !important; border-right: 1px solid var(--ps-border) !important; }
[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] { padding-top: 1rem !important; }
[data-testid="stSidebar"] p, [data-testid="stSidebar"] label { color: var(--ps-text-soft); }

.ps-brand { display: flex; align-items: center; gap: 12px; margin: 4px 0 16px 0; }
.ps-brand-logo { width: 36px; height: 36px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; color: var(--ps-accent); }
.ps-brand-logo svg { width: 36px; height: 36px; }
.ps-brand-name { font-weight: 600; font-size: 1.08rem; line-height: 1.1; color: var(--ps-text); letter-spacing: -0.015em; }
.ps-brand-tag { font-size: 0.72rem; color: var(--ps-muted); margin-top: 3px; }

.ps-user { background: var(--ps-surface-2); border: 1px solid var(--ps-border); border-radius: var(--ps-radius); padding: 12px 14px; margin-bottom: 10px; }
.ps-user .u-lbl { font-family: var(--ps-font-mono); font-size: 0.66rem; color: var(--ps-muted); text-transform: uppercase; letter-spacing: 0.08em; }
.ps-user .u-name { font-weight: 600; font-size: 0.95rem; margin: 5px 0 6px 0; color: var(--ps-text); word-break: break-word; }
.ps-user .u-meta { font-size: 0.76rem; color: var(--ps-muted); }

.ps-status { display: flex; align-items: center; gap: 8px; font-size: 0.78rem; color: var(--ps-muted); padding: 8px 12px; border-radius: var(--ps-radius-sm); background: var(--ps-sunken); border: 1px solid var(--ps-border); }
.ps-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--ps-ok); }
.ps-dot.off { background: var(--ps-warn); }

[data-testid="stSidebarNav"] span[data-testid="stSidebarNavSectionHeader"], [data-testid="stSidebarNav"] div[role="heading"] {
  font-family: var(--ps-font-mono) !important; font-size: 0.64rem !important; font-weight: 500 !important;
  text-transform: uppercase !important; letter-spacing: 0.12em !important; color: var(--ps-muted) !important; margin-top: 1rem !important;
}
[data-testid="stSidebarNav"] a {
  border-radius: var(--ps-radius-sm) !important; padding: 0.45rem 0.7rem !important; margin: 1px 0 !important;
  font-size: 0.875rem !important; font-weight: 500 !important; color: var(--ps-text-soft) !important;
  border-left: 2px solid transparent !important; transition: background 0.14s ease, color 0.14s ease !important;
}
[data-testid="stSidebarNav"] a:hover { background: var(--ps-surface-2) !important; color: var(--ps-text) !important; }
[data-testid="stSidebarNav"] a[aria-current="page"] {
  background: var(--ps-accent-soft) !important; color: var(--ps-accent) !important; font-weight: 600 !important;
  border-left: 2px solid var(--ps-accent) !important;
}

/* ============ 4. PAGE HEADER ============ */
.ps-page { padding: 4px 0 22px 0; margin-bottom: 8px; border-bottom: 1px solid var(--ps-border); }
.ps-eyebrow { font-family: var(--ps-font-mono); font-size: 0.7rem; font-weight: 500; letter-spacing: 0.12em; text-transform: uppercase; color: var(--ps-accent); }
.ps-page h1 {
  font-size: clamp(1.65rem, 3.2vw, 2.2rem) !important; font-weight: 600 !important; line-height: 1.15 !important;
  margin: 10px 0 10px 0 !important; color: var(--ps-text) !important; letter-spacing: -0.022em !important;
}
.ps-page p { color: var(--ps-muted) !important; font-size: clamp(0.9rem, 1.3vw, 0.98rem) !important; line-height: 1.6 !important; max-width: 760px; margin: 0 !important; }

/* ============ 5. CARDS ============ */
.ps-card {
  background: var(--ps-surface); border: 1px solid var(--ps-border); border-radius: var(--ps-radius);
  padding: 18px 20px; height: 100%; display: flex; flex-direction: column; justify-content: flex-start;
  box-shadow: var(--ps-shadow); transition: border-color 0.15s ease;
}
.ps-card:hover { border-color: var(--ps-border-strong); }
.ps-card-idx { font-family: var(--ps-font-mono); font-size: 0.72rem; font-weight: 500; color: var(--ps-accent); letter-spacing: 0.08em; }
.ps-card h4 { margin: 10px 0 6px 0 !important; font-size: 0.98rem !important; font-weight: 600 !important; color: var(--ps-text) !important; }
.ps-card p { color: var(--ps-muted) !important; font-size: 0.875rem !important; line-height: 1.55 !important; margin: 0 !important; }

/* ============ 6. CONTAINERS ============ */
[data-testid="stVerticalBlockBorderWrapper"], [class*="st-key-ps-box"], div[data-testid="stForm"], [data-testid="stExpander"] {
  background: var(--ps-surface) !important; border: 1px solid var(--ps-border) !important;
  border-radius: var(--ps-radius) !important; box-shadow: var(--ps-shadow) !important;
}
[data-testid="stVerticalBlockBorderWrapper"], [class*="st-key-ps-box"] { padding: 1.15rem 1.3rem !important; }
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary p { color: var(--ps-text) !important; font-weight: 500; }
[data-testid="stAlert"] { border-radius: var(--ps-radius) !important; border: 1px solid var(--ps-border) !important; }
[data-testid="stAlert"] p { color: var(--ps-text-soft) !important; }

/* ============ 7. KPI TILES ============ */
.ps-stat, [data-testid="stMetric"] {
  background: var(--ps-surface) !important; border: 1px solid var(--ps-border) !important; border-radius: var(--ps-radius) !important;
  padding: 14px 18px !important; box-shadow: var(--ps-shadow) !important; height: 100%;
}
.ps-stat .lbl, [data-testid="stMetricLabel"] {
  color: var(--ps-muted) !important; font-family: var(--ps-font-mono) !important; font-size: 0.66rem !important;
  font-weight: 500 !important; text-transform: uppercase !important; letter-spacing: 0.09em !important;
}
.ps-stat .val, [data-testid="stMetricValue"] {
  font-size: clamp(1.3rem, 2.3vw, 1.65rem) !important; font-weight: 600 !important; margin-top: 8px !important;
  color: var(--ps-text) !important; line-height: 1.15 !important; word-break: break-word; font-variant-numeric: tabular-nums; letter-spacing: -0.02em;
}
.ps-stat .sub { color: var(--ps-muted) !important; font-size: 0.78rem !important; margin-top: 6px !important; }

/* ============ 8. SECTIONS ============ */
.ps-section { margin: 34px 0 16px 0; padding-bottom: 10px; border-bottom: 1px solid var(--ps-border); }
.ps-section h3 { margin: 0 !important; font-size: clamp(1rem, 1.8vw, 1.12rem) !important; font-weight: 600 !important; color: var(--ps-text) !important; }
.ps-section p { margin: 4px 0 0 0 !important; color: var(--ps-muted) !important; font-size: 0.86rem !important; }
.ps-divider { height: 1px; margin: 26px 0; background: var(--ps-border); }

/* ============ 9. PIPELINE STEPS ============ */
.ps-steps {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  border: 1px solid var(--ps-border); border-radius: var(--ps-radius); overflow: hidden; background: var(--ps-surface);
}
.ps-step { padding: 12px 16px; border-right: 1px solid var(--ps-border); display: flex; flex-direction: column; gap: 4px; }
.ps-step:last-child { border-right: none; }
.ps-step .n { font-family: var(--ps-font-mono); font-size: 0.7rem; color: var(--ps-accent); letter-spacing: 0.08em; }
.ps-step .t { font-size: 0.86rem; font-weight: 500; color: var(--ps-text); line-height: 1.35; }

/* ============ 10. RESULT BANNERS, PILLS, TAGS ============ */
.ps-result { border-radius: var(--ps-radius); padding: 16px 20px; display: flex; gap: 16px; align-items: flex-start; margin: 14px 0 18px 0; border: 1px solid var(--ps-border); }
.ps-result-tag { font-family: var(--ps-font-mono); font-size: 0.66rem; font-weight: 500; letter-spacing: 0.1em; text-transform: uppercase; padding-top: 4px; flex-shrink: 0; min-width: 64px; }
.ps-result h2 { margin: 0 !important; font-size: clamp(1rem, 1.8vw, 1.12rem) !important; font-weight: 600 !important; color: var(--ps-text) !important; }
.ps-result p { margin: 4px 0 0 0 !important; color: var(--ps-text-soft) !important; font-size: 0.88rem !important; }
.ps-ok { background: var(--ps-ok-bg); border-left: 3px solid var(--ps-ok); } .ps-ok .ps-result-tag { color: var(--ps-ok); }
.ps-fail { background: var(--ps-danger-bg); border-left: 3px solid var(--ps-danger); } .ps-fail .ps-result-tag { color: var(--ps-danger); }
.ps-warn { background: var(--ps-warn-bg); border-left: 3px solid var(--ps-warn); } .ps-warn .ps-result-tag { color: var(--ps-warn); }

.ps-pill { display: inline-block; padding: 2px 8px; border-radius: 4px; font-family: var(--ps-font-mono); font-size: 0.68rem; font-weight: 500; letter-spacing: 0.03em; border: 1px solid transparent; }
.ps-pill.ok  { background: var(--ps-ok-bg); color: var(--ps-ok); }
.ps-pill.mid { background: var(--ps-warn-bg); color: var(--ps-warn); }
.ps-pill.no  { background: var(--ps-sunken); color: var(--ps-muted); border-color: var(--ps-border); }
.ps-pill.cv  { background: var(--ps-accent-soft); color: var(--ps-accent); }
.ps-pill.ai  { background: var(--ps-sunken); color: var(--ps-text-soft); border-color: var(--ps-border-strong); }

.ps-kicker { font-family: var(--ps-font-mono); font-size: 0.68rem; font-weight: 500; letter-spacing: 0.12em; text-transform: uppercase; color: var(--ps-accent); }

/* ============ 11. BUTTONS, TABS, INPUTS ============ */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button, .stLinkButton > a,
[data-testid="stPageLink-NavLink"], [data-testid="stPageLink"] a {
  min-height: 38px !important; border-radius: var(--ps-radius-sm) !important; font-weight: 500 !important; font-size: 0.875rem !important;
  padding: 0.4rem 1rem !important; border: 1px solid var(--ps-border-strong) !important; background: var(--ps-surface) !important;
  color: var(--ps-text) !important; transition: border-color 0.14s ease, background 0.14s ease !important; box-shadow: none !important;
}
.stButton > button p, .stFormSubmitButton > button p, .stDownloadButton > button p, [data-testid="stPageLink-NavLink"] p { color: inherit !important; font-size: 0.875rem !important; }
.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover, .stLinkButton > a:hover,
[data-testid="stPageLink-NavLink"]:hover, [data-testid="stPageLink"] a:hover {
  border-color: var(--ps-accent) !important; background: var(--ps-accent-soft) !important; color: var(--ps-text) !important;
}
.stButton > button[kind="primary"], .stFormSubmitButton > button[kind="primary"] {
  background: var(--ps-accent-solid) !important; border: 1px solid var(--ps-accent-solid) !important; color: var(--ps-accent-fg) !important; font-weight: 600 !important;
}
.stButton > button[kind="primary"] p, .stFormSubmitButton > button[kind="primary"] p { color: var(--ps-accent-fg) !important; }
.stButton > button[kind="primary"]:hover, .stFormSubmitButton > button[kind="primary"]:hover {
  background: var(--ps-accent-hover) !important; border-color: var(--ps-accent-hover) !important; color: var(--ps-accent-fg) !important;
}
.stButton > button:disabled { opacity: 0.45 !important; }

/* Underline tabs */
.stTabs [data-baseweb="tab-list"] { gap: 26px !important; background: transparent !important; padding: 0 !important; border: none !important; border-bottom: 1px solid var(--ps-border) !important; overflow-x: auto; }
.stTabs [data-baseweb="tab"] {
  padding: 10px 2px !important; background: transparent !important; border: none !important; border-bottom: 2px solid transparent !important;
  border-radius: 0 !important; color: var(--ps-muted) !important; font-weight: 500 !important; font-size: 0.88rem !important; white-space: nowrap; margin-bottom: -1px;
}
.stTabs [data-baseweb="tab"]:hover { color: var(--ps-text) !important; }
.stTabs [aria-selected="true"] { color: var(--ps-text) !important; border-bottom: 2px solid var(--ps-accent) !important; font-weight: 600 !important; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none !important; }

/* Upload / camera */
[data-testid="stFileUploaderDropzone"], [data-testid="stCameraInput"] {
  border-radius: var(--ps-radius) !important; background: var(--ps-sunken) !important; border: 1px dashed var(--ps-border-strong) !important;
  padding: 1.15rem !important; transition: border-color 0.15s ease !important;
}
[data-testid="stFileUploaderDropzone"]:hover, [data-testid="stCameraInput"]:hover { border-color: var(--ps-accent) !important; }
[data-testid="stFileUploaderDropzone"] *, [data-testid="stFileUploaderDropzone"] small { color: var(--ps-text-soft) !important; }
[data-testid="stFileUploaderDropzone"] button { color: var(--ps-text) !important; background: var(--ps-surface) !important; border: 1px solid var(--ps-border-strong) !important; }

/* Fields */
div[data-baseweb="input"] > div, div[data-baseweb="textarea"] > div, div[data-baseweb="select"] > div {
  background-color: var(--ps-surface) !important; color: var(--ps-text) !important; border-color: var(--ps-border-strong) !important; border-radius: var(--ps-radius-sm) !important;
}
div[data-baseweb="input"] input, div[data-baseweb="textarea"] textarea, div[data-baseweb="select"] * { color: var(--ps-text) !important; }
div[data-baseweb="input"] > div:focus-within, div[data-baseweb="textarea"] > div:focus-within, div[data-baseweb="select"] > div:focus-within {
  border-color: var(--ps-accent) !important; box-shadow: 0 0 0 3px var(--ps-accent-soft) !important;
}
[data-baseweb="popover"] ul, [data-baseweb="menu"], [data-baseweb="popover"] [role="listbox"] { background: var(--ps-surface) !important; color: var(--ps-text) !important; }
[data-baseweb="popover"] li { color: var(--ps-text) !important; }
[data-testid="stRadio"] label p, [data-testid="stCheckbox"] label p, [data-testid="stToggle"] label p { color: var(--ps-text-soft) !important; }

/* Chat */
[data-testid="stChatMessage"] { background: var(--ps-surface) !important; border: 1px solid var(--ps-border) !important; border-radius: var(--ps-radius) !important; padding: 0.9rem 1.1rem !important; box-shadow: none !important; }
[data-testid="stChatInput"] { background: var(--ps-surface) !important; border: 1px solid var(--ps-border-strong) !important; border-radius: var(--ps-radius) !important; }
[data-testid="stChatInput"] textarea { color: var(--ps-text) !important; }
[data-testid="stBottom"], [data-testid="stBottomBlockContainer"] { background: transparent !important; }
[data-testid="stImage"] img { border-radius: var(--ps-radius) !important; border: 1px solid var(--ps-border) !important; }

.ps-empty { text-align: center; padding: 40px 24px; border-radius: var(--ps-radius); background: var(--ps-surface); border: 1px dashed var(--ps-border-strong); margin: 12px 0; }
.ps-empty .em-icon { font-family: var(--ps-font-mono); font-size: 0.7rem; letter-spacing: 0.12em; text-transform: uppercase; color: var(--ps-accent); margin-bottom: 8px; }
.ps-empty h4 { margin: 0 0 4px 0 !important; font-size: 0.98rem !important; font-weight: 600 !important; color: var(--ps-text) !important; }
.ps-empty p { margin: 0 !important; font-size: 0.86rem !important; color: var(--ps-muted) !important; }

.ps-disclaimer { border: 1px solid var(--ps-border); border-left: 3px solid var(--ps-warn); background: var(--ps-warn-bg); padding: 12px 16px; border-radius: var(--ps-radius); color: var(--ps-text-soft) !important; font-size: 0.85rem; line-height: 1.55; }
.ps-disclaimer b { color: var(--ps-text); font-weight: 600; margin-right: 6px; }
.ps-mono { font-family: var(--ps-font-mono) !important; }

/* ============ 11b. PANELS, LISTS, TABLES ============ */
[class*="st-key-ps-box"] { height: 100%; }
[class*="st-key-ps-box"] > [data-testid="stVerticalBlock"] { gap: 0.65rem; }

.ps-plan-title { font-size: clamp(1.1rem, 2vw, 1.3rem); font-weight: 600; letter-spacing: -0.018em; color: var(--ps-text); margin: 8px 0 4px 0; }
.ps-list { list-style: none !important; margin: 10px 0 14px 0 !important; padding: 0 !important; }
.ps-list li { position: relative; padding: 8px 0 8px 20px !important; color: var(--ps-text-soft); font-size: 0.9rem; line-height: 1.5; border-bottom: 1px solid var(--ps-border); list-style: none !important; }
.ps-list li:last-child { border-bottom: none; }
.ps-list li::before { content: ""; position: absolute; left: 2px; top: 16px; width: 6px; height: 6px; border-radius: 1px; background: var(--ps-accent); }
.ps-list code { font-family: var(--ps-font-mono) !important; font-size: 0.8rem; }

.ps-table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
.ps-table { width: 100%; border-collapse: collapse; font-size: 0.88rem; }
.ps-table td { padding: 10px 8px; border-bottom: 1px solid var(--ps-border); vertical-align: middle; color: var(--ps-text-soft); }
.ps-table td:first-child { font-weight: 600; color: var(--ps-text); white-space: nowrap; padding-left: 0; }
.ps-table tr:last-child td { border-bottom: none; }
.ps-bar { background: var(--ps-sunken); border: 1px solid var(--ps-border); border-radius: 2px; height: 6px; margin-bottom: 3px; }
.ps-bar-fill { height: 100%; border-radius: 1px; background: var(--ps-accent); }

.ps-avatar { width: min(150px, 100%); aspect-ratio: 1; border-radius: var(--ps-radius); display: flex; align-items: center; justify-content: center; font-size: 3rem; font-weight: 600; background: var(--ps-accent-soft); color: var(--ps-accent); border: 1px solid var(--ps-border); }

/* ============ 12. RESPONSIVE ============ */
@media (max-width: 1024px) { .block-container { max-width: 100% !important; } }
@media (max-width: 900px) {
  [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; }
  [data-testid="stColumn"], [data-testid="column"] { flex: 1 1 calc(50% - 0.8rem) !important; min-width: calc(50% - 0.8rem) !important; width: auto !important; }
}
@media (max-width: 640px) {
  [data-testid="stColumn"], [data-testid="column"] { flex: 1 1 100% !important; min-width: 100% !important; }
  .block-container { padding-top: 0.75rem !important; padding-bottom: 2.5rem !important; }
  .ps-page { padding-bottom: 16px; }
  .ps-card { padding: 16px; }
  .ps-result { padding: 14px 16px; gap: 12px; flex-direction: column; }
  .ps-section { margin: 26px 0 14px 0; }
  .ps-step { border-right: none; border-bottom: 1px solid var(--ps-border); }
  .ps-step:last-child { border-bottom: none; }
  [data-testid="stVerticalBlockBorderWrapper"], [class*="st-key-ps-box"] { padding: 0.9rem !important; }
  [data-testid="stFileUploaderDropzone"], [data-testid="stCameraInput"] { padding: 0.9rem !important; }
  .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button { min-height: 44px !important; }
}



/* =====================================================================
   INSTRUMENT LAYER — precision biometric console (UI only)
   ===================================================================== */
:root {
  --ps-font-sans: 'Instrument Sans', 'Noto Sans Sinhala', 'Noto Sans Tamil', system-ui, -apple-system, 'Segoe UI', sans-serif;
  --ps-font-display: 'Space Grotesk', 'Instrument Sans', 'Noto Sans Sinhala', 'Noto Sans Tamil', system-ui, sans-serif;
  --ps-font-mono: 'IBM Plex Mono', ui-monospace, monospace;
  --ps-radius: 4px; --ps-radius-sm: 3px;
  --ps-ease: cubic-bezier(.16, 1, .3, 1);
}
[data-testid="stAppViewContainer"] h1, [data-testid="stAppViewContainer"] h2, [data-testid="stAppViewContainer"] h3,
[data-testid="stAppViewContainer"] h4, .ps-plan-title, .ps-stat .val, [data-testid="stMetricValue"], .ps-card h4 {
  font-family: var(--ps-font-display) !important; letter-spacing: -0.03em !important;
}

/* canvas: crosshair grid + scan noise */
[data-testid="stApp"] { background: var(--ps-bg) !important; }
[data-testid="stAppViewContainer"], [data-testid="stMain"] { background: transparent !important; }
[data-testid="stApp"]::before {
  content: ""; position: fixed; inset: 0; z-index: 0; pointer-events: none;
  background-image:
    linear-gradient(var(--ps-grid) 1px, transparent 1px), linear-gradient(90deg, var(--ps-grid) 1px, transparent 1px);
  background-size: 80px 80px; background-position: -1px -1px;
  -webkit-mask-image: linear-gradient(180deg, #000 0%, rgba(0,0,0,.25) 60%, transparent 100%);
          mask-image: linear-gradient(180deg, #000 0%, rgba(0,0,0,.25) 60%, transparent 100%);
}
[data-testid="stMain"], [data-testid="stSidebar"], [data-testid="stBottom"] { position: relative; z-index: 1; }

/* ---- TOP NAVIGATION BAR ---- */
[data-testid="stHeader"] {
  background: var(--ps-header) !important; backdrop-filter: blur(14px) saturate(140%); -webkit-backdrop-filter: blur(14px) saturate(140%);
  border-bottom: 1px solid var(--ps-border) !important; height: 3.5rem !important; z-index: 999 !important;
}
[data-testid="stHeader"] a, [data-testid="stHeader"] p { font-family: var(--ps-font-sans) !important; }
[data-testid="stHeader"] [data-testid="stIconMaterial"] { font-family: 'Material Symbols Rounded' !important; }
[data-testid="stTopNavLink"], [data-testid="stHeader"] nav a {
  font-size: .84rem !important; font-weight: 500 !important; color: var(--ps-muted) !important; border-radius: 3px !important;
  transition: color .15s ease, background .15s ease !important;
}
[data-testid="stTopNavLink"]:hover { color: var(--ps-text) !important; background: var(--ps-surface-2) !important; }
[data-testid="stTopNavLink"][aria-current="page"], [data-testid="stTopNavLink"][aria-current="page"] * { color: var(--ps-text) !important; }
[data-testid="stTopNavLink"][aria-current="page"] { box-shadow: inset 0 -2px 0 var(--ps-signal) !important; border-radius: 0 !important; }
[data-testid="stHeaderLogo"] img, [data-testid="stLogo"] { height: 1.6rem !important; }
[data-testid="stTopNavDropdownLink"] { border-radius: 3px !important; font-size: .86rem !important; }
[data-testid="stTopNavDropdownLink"]:hover { background: var(--ps-surface-2) !important; }
[data-testid="stTopNavDropdownLink"][aria-current="page"], [data-testid="stTopNavDropdownLink"][aria-current="page"] * { color: var(--ps-signal) !important; }
[data-baseweb="popover"] > div { background: var(--ps-surface) !important; border: 1px solid var(--ps-border-strong) !important; border-radius: var(--ps-radius) !important; }
.block-container { padding-top: 4.75rem !important; max-width: 1240px !important; }

/* ---- SIDEBAR (account drawer) ---- */
[data-testid="stSidebar"] { background: var(--ps-sidebar) !important; border-right: 1px solid var(--ps-border) !important; }
.ps-brand-logo { color: var(--ps-text); }
.ps-user, .ps-status { border-radius: var(--ps-radius) !important; }

/* ---- STATUS STRIP (under nav) ---- */
.ps-strip {
  display: flex; flex-wrap: wrap; gap: 6px 18px; justify-content: space-between; align-items: center;
  font-family: var(--ps-font-mono); font-size: .66rem; letter-spacing: .1em; text-transform: uppercase; color: var(--ps-muted);
  padding: 0 0 14px 0; margin: -6px 0 18px 0; border-bottom: 1px dashed var(--ps-border-strong);
}
.ps-strip span { display: inline-flex; align-items: center; gap: 7px; }
.ps-strip b { color: var(--ps-text); font-weight: 500; }
.ps-led { width: 6px; height: 6px; border-radius: 50%; background: var(--ps-ok); box-shadow: 0 0 0 3px var(--ps-ok-bg); animation: ps-led 2.4s ease-in-out infinite; }
.ps-led.warn { background: var(--ps-warn); box-shadow: 0 0 0 3px var(--ps-warn-bg); }
.ps-led.sig { background: var(--ps-signal); box-shadow: 0 0 0 3px var(--ps-signal-soft); }
@keyframes ps-led { 50% { opacity: .35; } }

/* ---- PAGE HEADER ---- */
.ps-page { border-bottom: 1px solid var(--ps-border); padding: 2px 0 26px 0; animation: ps-up .6s var(--ps-ease) both; }
.ps-eyebrow { font-family: var(--ps-font-mono) !important; font-size: .68rem !important; letter-spacing: .14em !important; color: var(--ps-muted) !important;
  display: inline-flex; align-items: center; gap: 10px; }
.ps-eyebrow::before { content: ""; width: 8px; height: 8px; background: var(--ps-signal); }
.ps-page h1 { font-weight: 600 !important; font-size: clamp(2rem, 4vw, 2.9rem) !important; letter-spacing: -0.045em !important; line-height: 1.02 !important; margin: 14px 0 12px 0 !important; }
.ps-page h1 .dim { color: var(--ps-muted) !important; }

/* ---- SURFACES: hairline panels with corner ticks ---- */
.ps-card, .ps-stat, [data-testid="stMetric"], [class*="st-key-ps-box"], [data-testid="stVerticalBlockBorderWrapper"],
div[data-testid="stForm"], [data-testid="stExpander"], .ps-steps, .ps-empty, .ps-user, [data-testid="stChatMessage"] {
  background: var(--ps-surface) !important; border: 1px solid var(--ps-border) !important; border-radius: var(--ps-radius) !important; box-shadow: none !important;
}
.ps-card, .ps-stat, [class*="st-key-ps-box"] { position: relative; transition: border-color .2s ease, background .2s ease !important; animation: ps-up .55s var(--ps-ease) both; }
.ps-card::before, .ps-stat::before, [class*="st-key-ps-box"]::before,
.ps-card::after, .ps-stat::after, [class*="st-key-ps-box"]::after {
  content: ""; position: absolute; width: 7px; height: 7px; pointer-events: none; border-color: var(--ps-tick); border-style: solid; transition: border-color .2s ease, width .25s var(--ps-ease), height .25s var(--ps-ease);
}
.ps-card::before, .ps-stat::before, [class*="st-key-ps-box"]::before { top: -1px; left: -1px; border-width: 1px 0 0 1px; }
.ps-card::after, .ps-stat::after, [class*="st-key-ps-box"]::after { bottom: -1px; right: -1px; border-width: 0 1px 1px 0; }
.ps-card:hover, .ps-stat:hover, [class*="st-key-ps-box"]:hover { border-color: var(--ps-border-strong) !important; background: var(--ps-surface-2) !important; }
.ps-card:hover::before, .ps-card:hover::after, .ps-stat:hover::before, .ps-stat:hover::after,
[class*="st-key-ps-box"]:hover::before, [class*="st-key-ps-box"]:hover::after { border-color: var(--ps-signal); width: 14px; height: 14px; }
.ps-card-idx { font-family: var(--ps-font-mono); font-size: .68rem; color: var(--ps-signal) !important; letter-spacing: .1em; }
.ps-stat .lbl, [data-testid="stMetricLabel"] { letter-spacing: .12em !important; }
.ps-stat .val, [data-testid="stMetricValue"] { font-weight: 500 !important; color: var(--ps-text) !important; font-size: clamp(1.5rem, 2.6vw, 2rem) !important; }

/* sections */
.ps-section { border-bottom: 0; padding: 0; margin: 46px 0 16px 0; display: grid; grid-template-columns: auto 1fr; column-gap: 14px; align-items: baseline; }
.ps-section::before { content: "//"; font-family: var(--ps-font-mono); font-size: .8rem; color: var(--ps-signal); grid-row: span 2; }
.ps-section h3 { font-weight: 600 !important; font-size: 1.15rem !important; }
.ps-section p { grid-column: 2; }
.ps-divider { background: var(--ps-border); }

/* steps */
.ps-steps { border-radius: var(--ps-radius) !important; }
.ps-step .n { font-family: var(--ps-font-mono); color: var(--ps-signal); }
.ps-step:hover { background: var(--ps-surface-2); }
.ps-list li::before { width: 5px; height: 5px; border-radius: 0; top: 16px; background: var(--ps-signal); }
.ps-kicker { color: var(--ps-signal) !important; }
.ps-pill { border-radius: 2px !important; }

/* buttons */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button, .stLinkButton > a,
[data-testid="stPageLink-NavLink"], [data-testid="stPageLink"] a {
  border-radius: var(--ps-radius-sm) !important; border: 1px solid var(--ps-border-strong) !important; background: transparent !important;
  font-family: var(--ps-font-sans) !important; letter-spacing: .01em; transition: background .15s ease, border-color .15s ease, color .15s ease !important;
}
.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover,
[data-testid="stPageLink-NavLink"]:hover, [data-testid="stPageLink"] a:hover { background: var(--ps-surface-2) !important; border-color: var(--ps-text-soft) !important; }
.stButton > button[kind="primary"], .stFormSubmitButton > button[kind="primary"], [data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"] {
  background: var(--ps-signal) !important; border: 1px solid var(--ps-signal) !important; color: #fff !important; box-shadow: none !important;
}
.stButton > button[kind="primary"]:hover, .stFormSubmitButton > button[kind="primary"]:hover, [data-testid="stBaseButton-primary"]:hover, [data-testid="stBaseButton-primaryFormSubmit"]:hover {
  background: var(--ps-signal-hover) !important; border-color: var(--ps-signal-hover) !important;
}
.stButton > button[kind="primary"] *, .stFormSubmitButton > button[kind="primary"] *, [data-testid="stBaseButton-primary"] *, [data-testid="stBaseButton-primaryFormSubmit"] * { color: #fff !important; }
[data-testid="stPageLink-NavLink"] *, .stButton > button:not([kind="primary"]) *, .stDownloadButton > button * { color: var(--ps-text) !important; }
[data-testid="stIconMaterial"] { color: var(--ps-text-soft) !important; }

/* tabs */
.stTabs [data-baseweb="tab"] { font-family: var(--ps-font-mono) !important; font-size: .74rem !important; letter-spacing: .08em; text-transform: uppercase; }
.stTabs [aria-selected="true"] { border-bottom: 2px solid var(--ps-signal) !important; color: var(--ps-text) !important; }

/* fields */
div[data-baseweb="input"] > div, div[data-baseweb="textarea"] > div, div[data-baseweb="select"] > div { border-radius: var(--ps-radius-sm) !important; background: var(--ps-sunken) !important; }
div[data-baseweb="input"] > div:focus-within, div[data-baseweb="textarea"] > div:focus-within, div[data-baseweb="select"] > div:focus-within {
  border-color: var(--ps-signal) !important; box-shadow: 0 0 0 3px var(--ps-signal-soft) !important;
}
[data-testid="stFileUploaderDropzone"], [data-testid="stCameraInput"] { border-radius: var(--ps-radius) !important; background:
  repeating-linear-gradient(-45deg, transparent 0 10px, var(--ps-hatch) 10px 11px), var(--ps-sunken) !important; }
[data-testid="stFileUploaderDropzone"]:hover, [data-testid="stCameraInput"]:hover { border-color: var(--ps-signal) !important; }
[data-testid="stAppViewContainer"] :not(pre) > code { background: var(--ps-sunken) !important; color: var(--ps-text) !important; border: 1px solid var(--ps-border); border-radius: 2px; padding: 1px 5px; }
[data-testid="stAlert"] > div, [data-testid="stAlertContainer"] { background: var(--ps-surface-2) !important; border: 1px solid var(--ps-border) !important; border-radius: var(--ps-radius) !important; color: var(--ps-text-soft) !important; }
[data-testid="stSidebar"] [data-testid="stToggle"] label p, [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p { color: var(--ps-text-soft) !important; }
[data-testid="stImage"] img { border-radius: var(--ps-radius) !important; }
.ps-result { border-radius: var(--ps-radius) !important; }
.ps-disclaimer { border-radius: var(--ps-radius) !important; }
.ps-avatar { border-radius: var(--ps-radius); background: var(--ps-surface-2); color: var(--ps-text); }
.ps-bar { border-radius: 0; } .ps-bar-fill { border-radius: 0; background: var(--ps-signal); }

@keyframes ps-up { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
[data-testid="stColumn"]:nth-child(2) .ps-card, [data-testid="stColumn"]:nth-child(2) [class*="st-key-ps-box"] { animation-delay: .06s; }
[data-testid="stColumn"]:nth-child(3) .ps-card { animation-delay: .12s; } [data-testid="stColumn"]:nth-child(4) .ps-card { animation-delay: .18s; }

/* =========== HERO =========== */
.ps-hero { display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, .95fr); gap: clamp(1.5rem, 4vw, 4rem); align-items: stretch; margin: 6px 0 22px 0; }
.ps-hero-copy { display: flex; flex-direction: column; justify-content: center; animation: ps-up .7s var(--ps-ease) both; }
.ps-hero h1 { font-family: var(--ps-font-display) !important; font-size: clamp(2.3rem, 4.6vw, 3.9rem) !important; font-weight: 600 !important; line-height: .96 !important;
  letter-spacing: -0.055em !important; margin: 18px 0 20px 0 !important; color: var(--ps-text) !important; }
.ps-hero h1 .sig { color: var(--ps-signal) !important; }
.ps-hero h1 .dim { color: var(--ps-muted) !important; }
.ps-hero p.lead { color: var(--ps-text-soft) !important; font-size: 1.04rem !important; line-height: 1.6 !important; max-width: 470px; margin: 0 0 26px 0 !important; }
.ps-specs { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); border-top: 1px solid var(--ps-border); border-bottom: 1px solid var(--ps-border); max-width: 560px; }
.ps-specs div { padding: 12px 12px 12px 0; }
.ps-specs div + div { padding-left: 12px; border-left: 1px solid var(--ps-border); }
.ps-specs b { display: block; font-family: var(--ps-font-display); font-size: 1.35rem; font-weight: 500; letter-spacing: -0.04em; color: var(--ps-text); line-height: 1.1; }
.ps-specs span { font-family: var(--ps-font-mono); font-size: .6rem; letter-spacing: .12em; text-transform: uppercase; color: var(--ps-muted); }

/* scanner */
.ps-scan { position: relative; border: 1px solid var(--ps-border-strong); border-radius: var(--ps-radius); background: var(--ps-scan-bg); overflow: hidden;
  min-height: 420px; animation: ps-up .8s .08s var(--ps-ease) both; }
.ps-scan::before { content: ""; position: absolute; inset: 0; pointer-events: none;
  background-image: radial-gradient(var(--ps-dot) 1px, transparent 1.3px); background-size: 14px 14px; opacity: .6; }
.ps-scan-head, .ps-scan-foot { position: absolute; left: 14px; right: 14px; display: flex; justify-content: space-between; z-index: 3;
  font-family: var(--ps-font-mono); font-size: .62rem; letter-spacing: .12em; text-transform: uppercase; color: var(--ps-muted); }
.ps-scan-head { top: 12px; } .ps-scan-foot { bottom: 12px; }
.ps-scan-head b, .ps-scan-foot b { color: var(--ps-text); font-weight: 500; }
.ps-scan svg { position: absolute; inset: 0; width: 100%; height: 100%; z-index: 1; }
.rg { fill: none; stroke: var(--ps-ridge); stroke-width: 1.35; stroke-linecap: round; stroke-dasharray: 900; stroke-dashoffset: 900; animation: ps-ridge 2.4s var(--ps-ease) forwards; }
.rg-hot { stroke: var(--ps-text); }
.mn { fill: none; stroke: var(--ps-signal); stroke-width: 1.4; opacity: 0; animation: ps-mn .4s var(--ps-ease) forwards; }
.mn-dot { fill: var(--ps-signal); opacity: 0; animation: ps-mn .4s var(--ps-ease) forwards; }
.mn-lbl { font-family: var(--ps-font-mono); font-size: 7.5px; letter-spacing: .1em; fill: var(--ps-text-soft); opacity: 0; animation: ps-mn .4s var(--ps-ease) forwards; }
.mn-ln { stroke: var(--ps-signal); stroke-width: .8; stroke-dasharray: 2 2; opacity: 0; animation: ps-mn .4s var(--ps-ease) forwards; }
.sc-line { fill: var(--ps-signal); }
.sc-glow { fill: url(#ps-scg); }
.sc { animation: ps-sweep 3.6s cubic-bezier(.45,0,.55,1) infinite alternate; }
.ret { fill: none; stroke: var(--ps-text-soft); stroke-width: 1; }
.ps-scan-match { position: absolute; right: 14px; bottom: 36px; z-index: 3; width: 190px; padding: 10px 12px; border: 1px solid var(--ps-border-strong);
  background: var(--ps-surface); border-radius: var(--ps-radius); opacity: 0; animation: ps-up .5s 2.3s var(--ps-ease) forwards; }
.ps-scan-match .k { font-family: var(--ps-font-mono); font-size: .58rem; letter-spacing: .12em; text-transform: uppercase; color: var(--ps-muted); display: flex; justify-content: space-between; }
.ps-scan-match .k i { font-style: normal; color: var(--ps-ok); }
.ps-scan-match .v { font-family: var(--ps-font-display); font-size: 1.7rem; font-weight: 500; letter-spacing: -0.04em; color: var(--ps-text); margin: 2px 0 6px 0; }
.ps-scan-match .bar { height: 3px; background: var(--ps-border); position: relative; }
.ps-scan-match .bar b { position: absolute; inset: 0 auto 0 0; width: 71%; background: var(--ps-signal); transform-origin: left; transform: scaleX(0); animation: ps-fill .9s 2.5s var(--ps-ease) forwards; }
.ps-scan-match .bar em { position: absolute; top: -3px; bottom: -3px; left: 56%; width: 1px; background: var(--ps-text-soft); }

@keyframes ps-ridge { to { stroke-dashoffset: 0; } }
@keyframes ps-mn { to { opacity: 1; } }
@keyframes ps-fill { to { transform: scaleX(1); } }
@keyframes ps-sweep { from { transform: translateY(40px); } to { transform: translateY(360px); } }

/* =========== BENTO =========== */
.ps-bento { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); grid-auto-rows: minmax(150px, auto); gap: 10px; margin: 10px 0 6px 0; }
.ps-cell { position: relative; border: 1px solid var(--ps-border); border-radius: var(--ps-radius); background: var(--ps-surface); padding: 16px 18px; overflow: hidden;
  display: flex; flex-direction: column; justify-content: space-between; transition: border-color .2s ease, background .2s ease; animation: ps-up .6s var(--ps-ease) both; }
.ps-cell:hover { border-color: var(--ps-border-strong); background: var(--ps-surface-2); }
.ps-cell .k { font-family: var(--ps-font-mono); font-size: .62rem; letter-spacing: .12em; text-transform: uppercase; color: var(--ps-muted); display: flex; justify-content: space-between; gap: 8px; }
.ps-cell .k i { font-style: normal; color: var(--ps-signal); }
.ps-cell .big { font-family: var(--ps-font-display); font-size: clamp(2.2rem, 4vw, 3.2rem); font-weight: 500; letter-spacing: -0.06em; line-height: 1; color: var(--ps-text); }
.ps-cell .big small { font-size: .38em; letter-spacing: -0.02em; color: var(--ps-muted); margin-left: 4px; }
.ps-cell p { margin: 6px 0 0 0 !important; font-size: .84rem !important; color: var(--ps-muted) !important; line-height: 1.5 !important; }
.ps-cell svg { width: 100%; display: block; }
.c-a { grid-column: span 3; grid-row: span 2; } .c-b { grid-column: span 3; } .c-c { grid-column: span 2; } .c-d { grid-column: span 1; }
.c-e { grid-column: span 2; } .c-f { grid-column: span 2; } .c-g { grid-column: span 2; }
.ps-cell:nth-child(2) { animation-delay: .05s; } .ps-cell:nth-child(3) { animation-delay: .1s; } .ps-cell:nth-child(4) { animation-delay: .15s; }
.ps-cell:nth-child(5) { animation-delay: .2s; } .ps-cell:nth-child(6) { animation-delay: .25s; } .ps-cell:nth-child(7) { animation-delay: .3s; }
.curve { fill: none; stroke-width: 1.6; stroke-dasharray: 400; stroke-dashoffset: 400; animation: ps-ridge 1.6s var(--ps-ease) .3s forwards; }
.curve.far { stroke: var(--ps-text); } .curve.frr { stroke: var(--ps-signal); }
.axis { stroke: var(--ps-border-strong); stroke-width: 1; }
.eer { fill: var(--ps-bg); stroke: var(--ps-text); stroke-width: 1.4; opacity: 0; animation: ps-mn .3s 1.6s forwards; }
.eer-l { font-family: var(--ps-font-mono); font-size: 8px; fill: var(--ps-muted); letter-spacing: .08em; }
.bars rect { fill: var(--ps-ridge); transform-origin: bottom; transform-box: fill-box; transform: scaleY(0); animation: ps-bar .8s var(--ps-ease) forwards; }
.bars rect.hot { fill: var(--ps-signal); }
@keyframes ps-bar { to { transform: scaleY(1); } }
.ps-langs { display: flex; gap: 6px; flex-wrap: wrap; }
.ps-langs span { font-family: var(--ps-font-display); font-size: 1.15rem; padding: 6px 10px; border: 1px solid var(--ps-border-strong); border-radius: 2px; color: var(--ps-text); }
.ps-lock { display: flex; align-items: flex-end; gap: 10px; }
.ps-hex { font-family: var(--ps-font-mono); font-size: .62rem; line-height: 1.5; color: var(--ps-ridge-strong); word-break: break-all; }

@media (max-width: 980px) {
  .ps-hero { grid-template-columns: 1fr; }
  .ps-bento { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .c-a, .c-b, .c-c, .c-d, .c-e, .c-f, .c-g { grid-column: span 2; grid-row: auto; }
  .c-d, .c-e { grid-column: span 1; }
}
@media (max-width: 560px) { .ps-specs { grid-template-columns: repeat(2, 1fr); } .ps-specs div:nth-child(3) { padding-left: 0; border-left: 0; } .ps-scan { min-height: 360px; } }

/* =========== TRANSITIONS =========== */
.ps-topbar { position: fixed; top: 0; left: 0; height: 2px; width: 100%; z-index: 999999; pointer-events: none; background: var(--ps-signal);
  transform-origin: left; animation: ps-topbar .6s var(--ps-ease) forwards; }
@keyframes ps-topbar { 0% { transform: scaleX(0); opacity: 1; } 75% { transform: scaleX(1); opacity: 1; } 100% { transform: scaleX(1); opacity: 0; } }
.ps-fx { position: fixed; inset: 0; z-index: 999995; display: flex; align-items: center; justify-content: center; pointer-events: none;
  background: var(--ps-bg); animation: ps-fx-out 1.8s var(--ps-ease) forwards; }
.ps-fx.out { animation-duration: 1.1s; }
.ps-fx::before { content: ""; position: absolute; inset: 0; background-image: linear-gradient(var(--ps-grid) 1px, transparent 1px), linear-gradient(90deg, var(--ps-grid) 1px, transparent 1px); background-size: 80px 80px; }
.ps-fx-box { position: relative; display: flex; flex-direction: column; align-items: center; gap: 12px; animation: ps-fx-box 1.8s var(--ps-ease) forwards; }
.ps-fx svg { width: 56px; height: 56px; }
.ps-fx .ring { fill: none; stroke: var(--ps-border-strong); stroke-width: 1; }
.ps-fx .arc { fill: none; stroke: var(--ps-signal); stroke-width: 2; stroke-linecap: square; stroke-dasharray: 176; stroke-dashoffset: 176;
  transform: rotate(-90deg); transform-origin: center; animation: ps-ridge .6s var(--ps-ease) .1s forwards; }
.ps-fx .tick { fill: none; stroke: var(--ps-text); stroke-width: 2; stroke-linecap: square; stroke-dasharray: 30; stroke-dashoffset: 30; animation: ps-ridge .3s var(--ps-ease) .6s forwards; }
.ps-fx .t1 { font-family: var(--ps-font-mono); font-size: .64rem; letter-spacing: .18em; text-transform: uppercase; color: var(--ps-signal); }
.ps-fx .t2 { font-family: var(--ps-font-display); font-size: 1.5rem; font-weight: 500; letter-spacing: -.04em; color: var(--ps-text); }
@keyframes ps-fx-out { 0%, 72% { opacity: 1; visibility: visible; } 100% { opacity: 0; visibility: hidden; } }
@keyframes ps-fx-box { 0% { opacity: 0; transform: translateY(6px); } 15%, 72% { opacity: 1; transform: none; } 100% { opacity: 0; } }

@media (prefers-reduced-motion: reduce) { * { transition: none !important; animation: none !important; scroll-behavior: auto !important; } }
"""

PALM_BIOMETRIC_SVG = """
<svg width="36" height="36" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <rect x="1" y="1" width="34" height="34" rx="8" stroke="currentColor" stroke-width="1.5"/>
  <path d="M8 13c2.4-3.4 5.9-5.2 10-5.2s7.6 1.8 10 5.2" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M9.5 24c0-5 3.8-9 8.5-9s8.5 4 8.5 9" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M13.5 26c0-3.1 2-5.5 4.5-5.5s4.5 2.4 4.5 5.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M18 27.5V25" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
</svg>
"""


def render_theme_toggle() -> str:
    """Dark/Light switcher in the sidebar, synced to theme_pref."""
    current = st.session_state.get("theme_pref", "dark")
    if current not in ("dark", "light"):
        current = "dark"
        st.session_state["theme_pref"] = "dark"

    is_light = st.sidebar.toggle(
        "Switch to light mode" if current == "dark" else "Switch to dark mode",
        value=(current == "light"),
        key="palmsense_theme_toggle",
    )
    st.session_state["theme_pref"] = "light" if is_light else "dark"
    return st.session_state["theme_pref"]


def inject_css(theme: str = "dark"):
    theme_css = f":root {{ {LIGHT_VARS if theme == 'light' else DARK_VARS} }}"
    st.markdown(f"<style>\n{theme_css}\n{BASE_CSS}\n</style>", unsafe_allow_html=True)


def plotly_layout(**overrides) -> dict:
    """Theme-aware Plotly layout."""
    theme = st.session_state.get("theme_pref", "dark")
    font_color = "#0E0E10" if theme == "light" else "#F2F2F0"
    grid_color = "rgba(15, 22, 35, 0.08)" if theme == "light" else "rgba(148, 163, 184, 0.14)"
    base = dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": font_color, "family": "Instrument Sans, sans-serif", "size": 12},
        colorway=["#FF4930", "#F2F2F0", "#3DDC84", "#F5B83D", "#7D7D85", "#5AB0FF"],
        xaxis=dict(gridcolor=grid_color, zerolinecolor=grid_color),
        yaxis=dict(gridcolor=grid_color, zerolinecolor=grid_color),
        margin=dict(l=14, r=14, t=42, b=14),
        autosize=True,
    )
    base.update(overrides)
    return base


def hero(badge: str, title: str, subtitle: str, show_art: bool = True):
    """Page header: eyebrow, title, one-line description. (show_art kept for compatibility.)"""
    if "<" not in title and " " in title.strip():
        head, _, last = title.strip().rpartition(" ")
        title = f'{head} <span class="dim">{last}</span>'
    st.markdown(
        f'<div class="ps-page"><div class="ps-eyebrow">{html.escape(badge)}</div>'
        f'<h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )


def active_threshold() -> float:
    """Accept threshold currently configured in settings.json for the active decision method."""
    from palmsense import config  # local import keeps this module light at import time
    m = config.load_settings()["matching"]
    return float(m["thresholds"][m["decision_method"]])


_HERO_ART = (
    '<div class="ps-scan">'
    '<div class="ps-scan-head"><span>Sensor · <b>palm ROI</b></span><span>256 × 256 · <b>live</b></span></div>'
    '<svg viewBox="0 0 360 400" preserveAspectRatio="xMidYMid meet" aria-hidden="true">'
    '<defs><linearGradient id="ps-scg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--ps-signal);stop-opacity:0"/><stop offset="1" style="stop-color:var(--ps-signal);stop-opacity:.12"/></linearGradient></defs>'
    '<path class="rg" style="animation-delay:0.00s" d="M186.3 218.6 L186.5 218.1 L186.7 217.6 L186.9 217.0 L187.0 216.5 L187.1 215.9 L187.2 215.3 L187.3 214.8 L187.4 214.2 L187.4 213.6 L187.4 213.0 L187.4 212.4 L187.3 211.8 L187.3 211.2 L187.1 210.6 L187.0 210.0 L186.8 209.5 L186.6 208.9 L186.4 208.4 L186.1 207.9 L185.9 207.4 L185.5 207.0 L185.2 206.6 L184.9 206.2 L184.5 205.9 L184.1 205.6 L183.7 205.3 L183.3 205.1 L182.9 204.9 L182.5 204.7 L182.1 204.5 L181.7 204.4 L181.3 204.3 L180.8 204.3 L180.4 204.2 L180.0 204.2 L179.6 204.2 L179.2 204.3 L178.7 204.3 L178.3 204.4 L177.9 204.5 L177.5 204.7 L177.1 204.9 L176.7 205.1 L176.3 205.3 L175.9 205.6 L175.5 205.9 L175.1 206.2 L174.8 206.6 L174.5 207.0 L174.1 207.4 L173.9 207.9 L173.6 208.4 L173.4 208.9 L173.2 209.5 L173.0 210.0 L172.9 210.6 L172.7 211.2 L172.7 211.8 L172.6 212.4 L172.6 213.0 L172.6 213.6 L172.6 214.2 L172.7 214.8 L172.8 215.3 L172.9 215.9 L173.0 216.5 L173.1 217.0 L173.3 217.6 L173.5 218.1 L173.7 218.6"/>'
    '<path class="rg" style="animation-delay:0.06s" d="M192.2 223.3 L192.6 222.3 L193.0 221.3 L193.4 220.3 L193.7 219.2 L194.0 218.1 L194.2 217.0 L194.4 215.9 L194.5 214.7 L194.6 213.5 L194.6 212.3 L194.5 211.1 L194.4 210.0 L194.2 208.8 L193.9 207.7 L193.6 206.5 L193.2 205.5 L192.8 204.4 L192.3 203.5 L191.8 202.5 L191.2 201.7 L190.6 200.8 L190.0 200.1 L189.3 199.4 L188.6 198.7 L187.9 198.1 L187.1 197.6 L186.4 197.1 L185.6 196.7 L184.9 196.3 L184.1 195.9 L183.3 195.6 L182.5 195.4 L181.7 195.2 L180.9 195.0 L180.0 194.9 L179.2 194.9 L178.4 194.9 L177.5 195.0 L176.7 195.1 L175.8 195.3 L175.0 195.6 L174.2 195.9 L173.4 196.3 L172.6 196.8 L171.8 197.4 L171.1 198.1 L170.4 198.8 L169.8 199.6 L169.2 200.5 L168.6 201.4 L168.1 202.3 L167.7 203.4 L167.3 204.4 L166.9 205.5 L166.6 206.6 L166.4 207.7 L166.2 208.9 L166.1 210.0 L166.0 211.2 L166.0 212.3 L166.0 213.5 L166.1 214.6 L166.2 215.7 L166.3 216.8 L166.5 217.9 L166.7 219.0 L166.9 220.1 L167.2 221.2 L167.5 222.2 L167.8 223.2"/>'
    '<path class="rg" style="animation-delay:0.12s" d="M198.3 228.6 L199.0 227.2 L199.6 225.7 L200.2 224.1 L200.7 222.5 L201.1 220.8 L201.4 219.0 L201.6 217.3 L201.8 215.5 L201.8 213.7 L201.7 212.0 L201.6 210.2 L201.3 208.4 L200.9 206.7 L200.5 205.1 L200.0 203.5 L199.4 201.9 L198.7 200.4 L198.0 199.0 L197.2 197.6 L196.4 196.3 L195.5 195.1 L194.6 194.0 L193.6 192.9 L192.7 191.9 L191.6 190.9 L190.6 190.0 L189.5 189.2 L188.4 188.4 L187.3 187.7 L186.2 187.1 L185.0 186.5 L183.8 186.0 L182.6 185.6 L181.3 185.3 L180.1 185.1 L178.8 185.0 L177.5 185.0 L176.2 185.1 L174.9 185.3 L173.7 185.7 L172.4 186.2 L171.2 186.8 L170.0 187.6 L168.9 188.4 L167.8 189.4 L166.7 190.5 L165.8 191.7 L164.9 192.9 L164.0 194.3 L163.3 195.7 L162.6 197.2 L162.0 198.7 L161.5 200.3 L161.0 201.9 L160.6 203.5 L160.3 205.2 L160.0 206.9 L159.8 208.5 L159.6 210.2 L159.5 211.9 L159.5 213.6 L159.5 215.2 L159.6 216.9 L159.7 218.6 L159.8 220.3 L160.1 221.9 L160.4 223.6 L160.7 225.2 L161.2 226.9 L161.7 228.5"/>'
    '<path class="rg" style="animation-delay:0.18s" d="M204.4 234.5 L205.3 232.5 L206.2 230.4 L206.9 228.3 L207.5 226.0 L208.0 223.7 L208.3 221.4 L208.6 219.0 L208.7 216.7 L208.6 214.3 L208.5 211.9 L208.2 209.6 L207.8 207.3 L207.3 205.1 L206.7 202.9 L206.0 200.8 L205.3 198.7 L204.4 196.8 L203.5 194.8 L202.6 193.0 L201.6 191.2 L200.5 189.5 L199.4 187.9 L198.2 186.3 L196.9 184.8 L195.7 183.4 L194.3 182.1 L192.9 180.8 L191.5 179.6 L190.0 178.6 L188.5 177.6 L186.9 176.8 L185.2 176.1 L183.6 175.5 L181.9 175.1 L180.2 174.9 L178.4 174.8 L176.7 174.9 L174.9 175.2 L173.2 175.6 L171.5 176.3 L169.9 177.1 L168.3 178.1 L166.8 179.2 L165.3 180.5 L163.9 181.9 L162.6 183.4 L161.4 185.1 L160.3 186.8 L159.2 188.6 L158.2 190.5 L157.4 192.5 L156.6 194.5 L155.8 196.5 L155.2 198.6 L154.6 200.7 L154.1 202.8 L153.6 205.0 L153.2 207.2 L152.9 209.4 L152.7 211.6 L152.5 213.9 L152.5 216.2 L152.5 218.4 L152.6 220.7 L152.8 223.0 L153.1 225.3 L153.5 227.6 L154.0 229.9 L154.7 232.0 L155.4 234.2"/>'
    '<path class="rg" style="animation-delay:0.24s" d="M210.2 240.6 L211.4 238.0 L212.4 235.4 L213.2 232.6 L213.9 229.8 L214.4 226.9 L214.7 223.9 L214.9 221.0 L215.0 218.0 L214.9 215.1 L214.7 212.2 L214.4 209.3 L214.0 206.5 L213.4 203.7 L212.8 201.0 L212.0 198.4 L211.2 195.8 L210.3 193.2 L209.3 190.8 L208.2 188.3 L207.1 186.0 L205.9 183.7 L204.5 181.5 L203.1 179.3 L201.7 177.3 L200.1 175.4 L198.4 173.5 L196.7 171.8 L194.8 170.3 L192.9 168.9 L190.9 167.7 L188.9 166.7 L186.8 165.9 L184.6 165.3 L182.4 165.0 L180.3 164.9 L178.1 165.0 L175.9 165.3 L173.7 165.9 L171.6 166.6 L169.6 167.6 L167.6 168.8 L165.6 170.1 L163.8 171.6 L162.0 173.3 L160.4 175.1 L158.8 177.0 L157.3 179.0 L155.8 181.1 L154.5 183.2 L153.2 185.5 L152.0 187.8 L150.9 190.2 L149.9 192.7 L149.0 195.2 L148.1 197.7 L147.3 200.4 L146.6 203.1 L146.1 205.9 L145.6 208.7 L145.2 211.5 L145.0 214.4 L144.9 217.4 L144.9 220.3 L145.1 223.3 L145.4 226.2 L145.9 229.1 L146.6 232.0 L147.4 234.8 L148.4 237.5 L149.5 240.0"/>'
    '<path class="rg" style="animation-delay:0.30s" d="M215.5 246.7 L216.8 243.6 L217.9 240.3 L218.8 236.9 L219.5 233.5 L220.1 230.1 L220.5 226.6 L220.8 223.1 L220.9 219.7 L220.9 216.2 L220.8 212.7 L220.6 209.3 L220.2 206.0 L219.7 202.6 L219.1 199.3 L218.4 196.0 L217.6 192.8 L216.7 189.6 L215.7 186.4 L214.5 183.3 L213.2 180.3 L211.8 177.4 L210.3 174.6 L208.6 171.9 L206.8 169.3 L204.8 166.9 L202.8 164.7 L200.6 162.7 L198.3 160.9 L195.9 159.4 L193.4 158.1 L190.9 157.1 L188.3 156.3 L185.6 155.9 L183.0 155.7 L180.4 155.7 L177.8 156.1 L175.2 156.6 L172.6 157.5 L170.2 158.5 L167.7 159.7 L165.4 161.1 L163.1 162.7 L160.9 164.5 L158.8 166.3 L156.8 168.3 L154.8 170.5 L152.9 172.7 L151.1 175.1 L149.4 177.5 L147.7 180.1 L146.2 182.8 L144.7 185.6 L143.3 188.5 L142.1 191.5 L140.9 194.6 L139.9 197.9 L139.0 201.2 L138.3 204.6 L137.7 208.1 L137.4 211.7 L137.2 215.3 L137.2 218.9 L137.4 222.5 L137.8 226.1 L138.5 229.6 L139.3 233.0 L140.3 236.4 L141.5 239.6 L142.9 242.7 L144.4 245.6"/>'
    '<path class="rg rg-hot" style="animation-delay:0.36s" d="M220.0 252.6 L221.5 248.9 L222.7 245.1 L223.8 241.3 L224.8 237.4 L225.5 233.5 L226.2 229.5 L226.6 225.6 L227.0 221.6 L227.2 217.6 L227.3 213.5 L227.2 209.5 L227.0 205.5 L226.7 201.5 L226.2 197.5 L225.6 193.5 L224.8 189.6 L223.8 185.7 L222.7 181.8 L221.4 178.1 L219.9 174.4 L218.2 170.9 L216.3 167.6 L214.2 164.4 L212.0 161.5 L209.6 158.7 L207.1 156.3 L204.4 154.1 L201.6 152.3 L198.7 150.7 L195.7 149.4 L192.7 148.5 L189.7 147.8 L186.6 147.5 L183.5 147.4 L180.5 147.6 L177.5 148.0 L174.5 148.7 L171.6 149.6 L168.8 150.7 L166.0 152.0 L163.2 153.5 L160.5 155.2 L157.9 157.0 L155.3 158.9 L152.8 161.0 L150.4 163.3 L148.1 165.8 L145.8 168.4 L143.6 171.2 L141.5 174.1 L139.6 177.3 L137.7 180.6 L136.1 184.1 L134.6 187.7 L133.2 191.5 L132.1 195.4 L131.2 199.5 L130.5 203.6 L130.1 207.8 L129.9 212.1 L129.9 216.3 L130.2 220.6 L130.7 224.8 L131.4 228.9 L132.4 232.9 L133.6 236.8 L134.9 240.5 L136.5 244.1 L138.1 247.6 L140.0 250.9"/>'
    '<path class="rg rg-hot" style="animation-delay:0.42s" d="M224.0 258.4 L225.8 254.3 L227.4 250.2 L228.8 246.0 L230.0 241.7 L231.2 237.3 L232.1 232.9 L233.0 228.4 L233.6 223.9 L234.2 219.3 L234.5 214.6 L234.7 209.9 L234.7 205.2 L234.5 200.5 L234.0 195.8 L233.4 191.0 L232.5 186.4 L231.4 181.8 L230.0 177.3 L228.4 172.9 L226.6 168.8 L224.5 164.8 L222.1 161.0 L219.6 157.6 L216.9 154.4 L214.0 151.5 L211.0 148.9 L207.8 146.7 L204.6 144.7 L201.2 143.1 L197.8 141.9 L194.4 140.9 L191.0 140.2 L187.5 139.8 L184.1 139.7 L180.7 139.8 L177.3 140.1 L173.9 140.7 L170.6 141.5 L167.3 142.4 L164.0 143.6 L160.8 145.0 L157.6 146.6 L154.4 148.4 L151.3 150.4 L148.3 152.7 L145.4 155.2 L142.6 158.0 L139.8 161.0 L137.2 164.3 L134.8 167.8 L132.6 171.6 L130.5 175.6 L128.7 179.8 L127.1 184.2 L125.8 188.7 L124.8 193.4 L124.0 198.2 L123.5 203.0 L123.3 207.9 L123.3 212.8 L123.6 217.6 L124.2 222.4 L125.0 227.1 L126.0 231.7 L127.2 236.1 L128.6 240.4 L130.1 244.6 L131.9 248.7 L133.7 252.6 L135.7 256.4"/>'
    '<path class="rg" style="animation-delay:0.48s" d="M228.1 264.6 L230.3 260.3 L232.3 255.8 L234.2 251.3 L235.9 246.6 L237.5 241.8 L238.9 236.9 L240.1 231.8 L241.2 226.7 L242.0 221.4 L242.6 216.0 L242.9 210.6 L242.9 205.2 L242.7 199.7 L242.2 194.2 L241.3 188.8 L240.2 183.5 L238.8 178.3 L237.0 173.3 L235.0 168.4 L232.7 163.9 L230.2 159.5 L227.4 155.5 L224.4 151.8 L221.2 148.4 L217.9 145.4 L214.5 142.6 L210.9 140.2 L207.3 138.1 L203.6 136.3 L199.9 134.8 L196.1 133.6 L192.3 132.6 L188.5 131.9 L184.7 131.4 L180.8 131.2 L177.0 131.2 L173.2 131.5 L169.3 132.0 L165.5 132.8 L161.7 133.8 L157.9 135.1 L154.2 136.8 L150.5 138.7 L146.9 141.0 L143.4 143.6 L140.0 146.6 L136.8 149.9 L133.7 153.6 L130.9 157.5 L128.3 161.8 L125.9 166.3 L123.8 171.1 L122.1 176.1 L120.6 181.3 L119.4 186.5 L118.5 191.9 L117.9 197.4 L117.5 202.8 L117.5 208.3 L117.7 213.7 L118.2 219.0 L118.9 224.3 L119.7 229.5 L120.8 234.5 L122.1 239.5 L123.5 244.4 L125.1 249.2 L126.9 253.8 L128.8 258.4 L130.8 262.8"/>'
    '<path class="rg" style="animation-delay:0.54s" d="M232.6 271.8 L235.4 267.2 L238.0 262.5 L240.4 257.6 L242.6 252.4 L244.7 247.1 L246.5 241.5 L248.0 235.8 L249.2 229.9 L250.2 223.9 L250.8 217.8 L251.1 211.6 L251.0 205.4 L250.6 199.2 L249.8 193.1 L248.6 187.1 L247.1 181.2 L245.3 175.5 L243.2 170.1 L240.7 164.9 L238.0 160.0 L235.1 155.3 L232.0 151.0 L228.6 147.0 L225.2 143.3 L221.5 139.9 L217.8 136.8 L214.0 134.0 L210.1 131.5 L206.1 129.2 L202.1 127.2 L198.0 125.4 L193.9 123.9 L189.6 122.7 L185.4 121.8 L181.1 121.1 L176.7 120.7 L172.3 120.7 L167.9 121.1 L163.5 121.8 L159.1 122.9 L154.8 124.4 L150.5 126.4 L146.3 128.8 L142.3 131.6 L138.4 134.8 L134.8 138.5 L131.3 142.6 L128.1 147.0 L125.2 151.8 L122.5 156.8 L120.2 162.1 L118.2 167.6 L116.5 173.3 L115.0 179.1 L113.9 185.0 L113.1 190.9 L112.5 196.9 L112.2 202.9 L112.2 208.8 L112.3 214.7 L112.7 220.6 L113.3 226.4 L114.0 232.2 L115.0 237.9 L116.2 243.6 L117.5 249.1 L119.1 254.6 L120.9 260.1 L122.8 265.4 L125.1 270.5"/>'
    '<path class="rg" style="animation-delay:0.60s" d="M237.8 280.2 L241.1 275.3 L244.2 270.2 L247.1 264.7 L249.8 259.0 L252.1 252.9 L254.1 246.7 L255.8 240.2 L257.0 233.5 L257.9 226.7 L258.4 219.9 L258.5 213.0 L258.2 206.1 L257.5 199.3 L256.3 192.6 L254.9 186.1 L253.0 179.7 L250.9 173.6 L248.4 167.7 L245.7 162.1 L242.8 156.8 L239.7 151.7 L236.3 146.9 L232.8 142.4 L229.2 138.1 L225.4 134.1 L221.6 130.4 L217.5 126.9 L213.4 123.7 L209.2 120.7 L204.8 118.0 L200.3 115.6 L195.7 113.6 L191.0 111.8 L186.2 110.5 L181.3 109.6 L176.4 109.1 L171.4 109.1 L166.4 109.5 L161.5 110.5 L156.6 112.0 L151.7 114.1 L147.1 116.6 L142.5 119.7 L138.2 123.3 L134.1 127.3 L130.3 131.8 L126.7 136.6 L123.4 141.8 L120.5 147.2 L117.8 152.9 L115.4 158.8 L113.3 164.9 L111.6 171.1 L110.0 177.4 L108.8 183.7 L107.8 190.1 L107.0 196.6 L106.4 203.0 L106.1 209.5 L106.0 216.0 L106.1 222.5 L106.5 229.0 L107.0 235.5 L107.9 242.0 L109.0 248.5 L110.4 254.9 L112.0 261.2 L114.0 267.3 L116.3 273.4 L118.9 279.2"/>'
    '<path class="rg" style="animation-delay:0.66s" d="M243.2 289.6 L247.0 284.2 L250.5 278.4 L253.7 272.2 L256.6 265.7 L259.0 258.9 L261.0 251.9 L262.6 244.6 L263.8 237.2 L264.5 229.7 L264.8 222.2 L264.6 214.6 L264.1 207.2 L263.1 199.8 L261.8 192.6 L260.1 185.6 L258.2 178.7 L255.9 172.1 L253.4 165.7 L250.7 159.5 L247.7 153.6 L244.6 147.8 L241.3 142.3 L237.7 137.1 L234.0 132.0 L230.2 127.2 L226.1 122.6 L221.8 118.3 L217.4 114.3 L212.8 110.6 L207.9 107.3 L203.0 104.5 L197.8 102.0 L192.5 100.1 L187.1 98.7 L181.6 97.8 L176.1 97.5 L170.6 97.9 L165.1 98.8 L159.6 100.4 L154.3 102.6 L149.1 105.3 L144.1 108.6 L139.4 112.4 L134.9 116.7 L130.6 121.4 L126.6 126.4 L122.9 131.8 L119.5 137.5 L116.3 143.4 L113.4 149.5 L110.8 155.8 L108.4 162.2 L106.3 168.8 L104.4 175.5 L102.8 182.2 L101.3 189.1 L100.2 196.1 L99.2 203.2 L98.5 210.3 L98.2 217.6 L98.1 224.9 L98.3 232.2 L98.8 239.6 L99.8 246.9 L101.1 254.1 L102.8 261.3 L104.8 268.2 L107.3 275.0 L110.2 281.4 L113.5 287.6"/>'
    '<path class="rg" style="animation-delay:0.72s" d="M248.3 299.1 L252.3 293.0 L256.0 286.5 L259.3 279.5 L262.2 272.2 L264.6 264.6 L266.6 256.8 L268.1 248.9 L269.1 240.8 L269.7 232.7 L269.9 224.6 L269.7 216.5 L269.1 208.5 L268.2 200.6 L266.9 192.9 L265.4 185.3 L263.5 177.9 L261.5 170.6 L259.1 163.4 L256.5 156.5 L253.7 149.7 L250.6 143.1 L247.3 136.7 L243.8 130.4 L239.9 124.5 L235.8 118.8 L231.4 113.4 L226.8 108.4 L221.9 103.9 L216.7 99.8 L211.3 96.2 L205.7 93.1 L199.9 90.7 L194.0 88.9 L188.0 87.8 L181.9 87.4 L175.9 87.6 L169.9 88.6 L163.9 90.1 L158.1 92.3 L152.5 95.1 L147.0 98.5 L141.8 102.3 L136.8 106.6 L132.0 111.3 L127.5 116.3 L123.2 121.7 L119.2 127.3 L115.4 133.2 L111.8 139.3 L108.4 145.6 L105.3 152.2 L102.4 158.9 L99.7 165.8 L97.3 172.9 L95.2 180.3 L93.3 187.8 L91.8 195.5 L90.5 203.3 L89.7 211.3 L89.2 219.4 L89.2 227.6 L89.6 235.8 L90.5 243.9 L91.8 252.0 L93.7 259.9 L96.0 267.5 L98.7 274.9 L101.9 282.0 L105.5 288.6 L109.4 294.9"/>'
    '<path class="rg" style="animation-delay:0.78s" d="M252.2 307.9 L256.4 301.1 L260.2 293.7 L263.6 286.0 L266.5 278.1 L268.9 269.8 L270.9 261.4 L272.4 252.9 L273.5 244.3 L274.3 235.7 L274.6 227.1 L274.6 218.6 L274.3 210.0 L273.7 201.6 L272.8 193.2 L271.6 184.9 L270.1 176.7 L268.3 168.5 L266.2 160.5 L263.8 152.6 L261.0 144.8 L258.0 137.3 L254.5 129.9 L250.7 122.9 L246.5 116.1 L242.0 109.8 L237.1 103.9 L231.9 98.5 L226.3 93.7 L220.5 89.6 L214.5 86.0 L208.2 83.2 L201.8 81.1 L195.3 79.8 L188.8 79.1 L182.2 79.2 L175.7 80.0 L169.3 81.4 L163.1 83.4 L156.9 85.9 L151.0 89.0 L145.2 92.6 L139.6 96.6 L134.2 100.9 L129.0 105.6 L124.0 110.7 L119.2 116.0 L114.6 121.7 L110.2 127.7 L106.0 133.9 L102.0 140.5 L98.3 147.4 L94.8 154.6 L91.6 162.1 L88.7 169.9 L86.3 178.0 L84.2 186.4 L82.6 195.0 L81.4 203.7 L80.7 212.6 L80.6 221.6 L81.0 230.6 L81.9 239.5 L83.4 248.2 L85.4 256.8 L87.9 265.1 L90.9 273.0 L94.3 280.6 L98.1 287.8 L102.3 294.6 L106.8 300.9"/>'
    '<path class="rg" style="animation-delay:0.84s" d="M254.9 315.5 L259.2 308.0 L263.1 300.1 L266.6 291.9 L269.7 283.5 L272.3 274.8 L274.6 266.0 L276.5 257.1 L278.0 248.1 L279.2 239.1 L280.0 230.0 L280.6 220.9 L280.8 211.7 L280.7 202.6 L280.2 193.4 L279.4 184.2 L278.2 175.1 L276.6 166.0 L274.6 157.0 L272.2 148.1 L269.3 139.5 L266.0 131.1 L262.1 123.0 L257.8 115.3 L253.1 108.1 L247.9 101.5 L242.4 95.4 L236.5 90.0 L230.3 85.3 L223.8 81.3 L217.1 78.1 L210.3 75.6 L203.4 73.9 L196.4 72.9 L189.4 72.5 L182.5 72.8 L175.7 73.7 L168.9 75.2 L162.3 77.2 L155.8 79.6 L149.4 82.6 L143.1 85.9 L137.0 89.6 L131.0 93.8 L125.2 98.3 L119.5 103.2 L114.0 108.6 L108.7 114.3 L103.6 120.5 L98.8 127.2 L94.2 134.3 L90.0 141.8 L86.1 149.8 L82.7 158.2 L79.8 166.9 L77.3 176.0 L75.4 185.3 L74.1 194.8 L73.3 204.5 L73.1 214.2 L73.6 223.9 L74.6 233.5 L76.2 242.9 L78.3 252.1 L80.9 261.0 L83.9 269.5 L87.4 277.8 L91.2 285.6 L95.4 293.1 L99.9 300.1 L104.6 306.8"/>'
    '<path class="rg" style="animation-delay:0.90s" d="M256.5 322.2 L261.2 314.4 L265.5 306.2 L269.4 297.8 L272.9 289.1 L276.1 280.3 L278.9 271.2 L281.5 262.0 L283.7 252.6 L285.5 243.1 L287.0 233.4 L288.2 223.6 L288.9 213.7 L289.3 203.7 L289.2 193.6 L288.6 183.4 L287.5 173.3 L285.8 163.3 L283.6 153.4 L280.8 143.8 L277.5 134.4 L273.6 125.5 L269.2 117.0 L264.2 109.0 L258.8 101.7 L252.9 95.0 L246.7 89.0 L240.2 83.7 L233.4 79.1 L226.4 75.3 L219.2 72.2 L212.0 69.8 L204.7 68.1 L197.4 67.0 L190.1 66.5 L182.8 66.5 L175.6 67.0 L168.4 68.1 L161.3 69.6 L154.2 71.6 L147.3 74.0 L140.4 76.9 L133.5 80.4 L126.8 84.3 L120.3 88.8 L113.9 93.9 L107.7 99.5 L101.8 105.7 L96.2 112.6 L90.9 120.0 L86.1 127.9 L81.7 136.5 L77.9 145.4 L74.6 154.9 L71.9 164.6 L69.8 174.7 L68.3 184.9 L67.5 195.2 L67.3 205.6 L67.6 216.0 L68.6 226.2 L70.1 236.2 L72.1 246.0 L74.5 255.6 L77.4 264.9 L80.6 273.8 L84.2 282.5 L88.1 290.8 L92.3 298.9 L96.7 306.6 L101.5 314.0"/>'
    '<path class="rg" style="animation-delay:0.96s" d="M258.0 329.1 L263.2 321.2 L268.2 313.1 L272.8 304.6 L277.1 295.9 L281.1 286.9 L284.7 277.5 L288.0 267.9 L291.0 258.0 L293.5 247.9 L295.6 237.5 L297.2 226.8 L298.3 216.0 L298.8 205.0 L298.7 194.0 L298.0 182.9 L296.6 172.0 L294.5 161.2 L291.8 150.6 L288.5 140.4 L284.5 130.6 L279.9 121.4 L274.8 112.7 L269.2 104.6 L263.2 97.2 L256.8 90.5 L250.1 84.4 L243.2 79.1 L236.0 74.4 L228.7 70.4 L221.3 67.0 L213.8 64.1 L206.2 61.9 L198.5 60.1 L190.9 58.9 L183.2 58.2 L175.5 58.0 L167.7 58.4 L160.0 59.3 L152.2 60.8 L144.5 62.9 L136.9 65.6 L129.3 69.1 L121.9 73.2 L114.7 78.1 L107.8 83.8 L101.2 90.2 L94.9 97.3 L89.1 105.2 L83.8 113.6 L79.0 122.7 L74.8 132.3 L71.2 142.4 L68.3 152.8 L66.0 163.4 L64.3 174.3 L63.3 185.2 L62.8 196.1 L62.9 207.0 L63.5 217.8 L64.6 228.5 L66.2 239.0 L68.2 249.3 L70.5 259.4 L73.2 269.3 L76.3 278.9 L79.7 288.4 L83.5 297.6 L87.6 306.6 L92.0 315.3 L96.9 323.7"/>'
    '<path class="ret" d="M40 70V50h20M320 70V50h-20M40 350v20h20M320 350v20h-20"/>'
    '<g style="animation-delay:1.5s"><rect class="mn" style="animation-delay:1.5s" x="236" y="150" width="10" height="10"/><line class="mn-ln" style="animation-delay:1.55s" x1="246" y1="155" x2="276" y2="112"/><text class="mn-lbl" style="animation-delay:1.6s" x="246" y="106">BIFURCATION</text></g>'
    '<rect class="mn" style="animation-delay:1.75s" x="104" y="252" width="10" height="10"/><line class="mn-ln" style="animation-delay:1.8s" x1="104" y1="257" x2="72" y2="300"/><text class="mn-lbl" style="animation-delay:1.85s" x="40" y="312">RIDGE END</text>'
    '<rect class="mn" style="animation-delay:2s" x="175" y="209" width="10" height="10"/><circle class="mn-dot" style="animation-delay:2s" cx="180" cy="214" r="1.8"/><text class="mn-lbl" style="animation-delay:2.05s" x="190" y="232">CORE</text>'
    '<g class="sc"><rect class="sc-glow" x="0" y="-40" width="360" height="40"/><rect class="sc-line" x="0" y="0" width="360" height="1.2"/></g>'
    '</svg>'
    '<div class="ps-scan-match"><div class="k"><span>Fusion score</span><i>● match</i></div><div class="v">0.712</div><div class="bar"><b></b><em></em></div></div>'
    '<div class="ps-scan-foot"><span>Minutiae · <b>3</b></span><span>Threshold · <b>__PS_THR3__</b></span></div>'
    '</div>'
)


def home_hero(badge: str, title_plain: str, title_accent: str, subtitle: str, tags: list | None = None):
    """Landing hero: headline + spec row on the left, animated ridge scanner on the right."""
    specs = "".join(f"<div><b>{html.escape(v)}</b><span>{html.escape(k)}</span></div>" for k, v in (tags or []))
    st.markdown(
        '<div class="ps-hero"><div class="ps-hero-copy">'
        f'<div class="ps-eyebrow">{html.escape(badge)}</div>'
        f'<h1>{html.escape(title_plain)}<span class="sig">.</span><br><span class="dim">{html.escape(title_accent)}</span></h1>'
        f'<p class="lead">{html.escape(subtitle)}</p>'
        f'<div class="ps-specs">{specs}</div></div>'
        f'{_HERO_ART.replace("__PS_THR3__", f"{active_threshold():.3f}")}</div>',
        unsafe_allow_html=True,
    )


_BENTO = (
    '<div class="ps-bento">'
    '<div class="ps-cell c-a"><div class="k"><span>Error trade-off</span><i>EER</i></div>'
    '<svg viewBox="0 0 300 150" aria-hidden="true">'
    '<line class="axis" x1="20" y1="130" x2="290" y2="130"/><line class="axis" x1="20" y1="10" x2="20" y2="130"/>'
    '<path class="curve far" d="M20 18C80 22 120 60 155 96S240 128 290 129"/>'
    '<path class="curve frr" d="M20 129C80 128 120 110 155 96S230 30 290 16"/>'
    '<circle class="eer" cx="155" cy="96" r="4"/><text class="eer-l" x="163" y="114">FAR = FRR</text>'
    '<text class="eer-l" x="24" y="146">LOW THRESHOLD</text><text class="eer-l" x="222" y="146">HIGH</text></svg>'
    '<div><div class="big">__PS_THR2__<small>threshold</small></div><p>Set where impostor accepts (FAR) and genuine rejects (FRR) cross, on one half of the people, tested on the other.</p></div></div>'
    '<div class="ps-cell c-b"><div class="k"><span>Pipeline</span><i>12 stages</i></div>'
    '<svg viewBox="0 0 300 70" class="bars" aria-hidden="true">'
    + "".join(
        f'<rect class="{"hot" if i == 9 else ""}" style="animation-delay:{0.25 + i * 0.05:.2f}s" x="{i * 25 + 2}" y="{70 - h}" width="18" height="{h}"/>'
        for i, h in enumerate([22, 34, 48, 40, 56, 30, 44, 38, 52, 68, 28, 20])
    )
    + '</svg><p>Quality → segmentation → alignment → ROI → enhancement → features → match.</p></div>'
    '<div class="ps-cell c-c"><div class="k"><span>Features</span><i>1:1</i></div><div class="big">1,184<small>values</small></div><p>1,024 line-map + 160 LBP texture, fused 50 / 50.</p></div>'
    '<div class="ps-cell c-d"><div class="k"><span>Photos</span></div><div class="big">0</div><p>Raw images kept.</p></div>'
    '<div class="ps-cell c-e"><div class="k"><span>Template</span><i>Fernet</i></div>'
    '<div class="ps-hex">gAAAAABn4x9Qk2Lr0vT7mZcH8sWq1uY3nE5pK0aD9fR6jB2xL4oV8tN1cM7yU3iS5eG0hA6wQ2zX9bP4kJ…</div><p>Encrypted at rest.</p></div>'
    '<div class="ps-cell c-f"><div class="k"><span>Reading</span><i>RAG</i></div><div class="big">51<small>entries</small></div><p>Curated palmistry knowledge, grounded answers only.</p></div>'
    '<div class="ps-cell c-g"><div class="k"><span>Languages</span></div><div class="ps-langs"><span>EN</span><span>සිං</span><span>தமி</span></div><p>Full report in three languages.</p></div>'
    '</div>'
)


def bento():
    st.markdown(_BENTO.replace("__PS_THR2__", f"{active_threshold():.2f}"), unsafe_allow_html=True)


def status_strip(left: list[tuple[str, str, str]], right: list[tuple[str, str, str]]):
    """Thin console-style status line under the navigation bar. Items: (led_class, label, value)."""
    def items(xs):
        out = []
        for c, l, v in xs:
            led = '<i class="ps-led ' + c + '"></i>' if c else ""
            out.append("<span>" + led + html.escape(l) + " <b>" + html.escape(v) + "</b></span>")
        return "".join(out)
    st.markdown(f"<div class='ps-strip'><div style='display:flex;gap:18px;flex-wrap:wrap'>{items(left)}</div>"
                f"<div style='display:flex;gap:18px;flex-wrap:wrap'>{items(right)}</div></div>", unsafe_allow_html=True)


def section(title: str, subtitle: str = ""):
    sub = f"<p>{html.escape(subtitle)}</p>" if subtitle else ""
    st.markdown(f'<div class="ps-section"><h3>{html.escape(title)}</h3>{sub}</div>', unsafe_allow_html=True)


def divider():
    st.markdown('<div class="ps-divider"></div>', unsafe_allow_html=True)


def card(icon: str, title: str, text: str):
    """Info card. `icon` is shown as a small index label (e.g. '01')."""
    idx = f'<div class="ps-card-idx">{html.escape(icon)}</div>' if icon else ""
    st.markdown(
        f'<div class="ps-card">{idx}<h4>{html.escape(title)}</h4><p>{html.escape(text)}</p></div>',
        unsafe_allow_html=True,
    )


def empty_state(icon: str, title: str, subtitle: str):
    tag = f'<div class="em-icon">{html.escape(icon)}</div>' if icon else ""
    st.markdown(
        f'<div class="ps-empty">{tag}<h4>{html.escape(title)}</h4><p>{html.escape(subtitle)}</p></div>',
        unsafe_allow_html=True,
    )


def flow(steps: list[str]):
    cells = "".join(
        f'<div class="ps-step"><span class="n">{i + 1:02d}</span><span class="t">{html.escape(s)}</span></div>'
        for i, s in enumerate(steps)
    )
    st.markdown(f'<div class="ps-steps">{cells}</div>', unsafe_allow_html=True)


def result_banner(kind: str, title: str, detail: str):
    tag = {"ok": "Success", "fail": "Failed", "warn": "Notice"}[kind]
    st.markdown(
        f'<div class="ps-result ps-{kind}"><div class="ps-result-tag">{tag}</div><div>'
        f'<h2>{html.escape(title)}</h2><p>{html.escape(detail)}</p></div></div>',
        unsafe_allow_html=True,
    )


def stat(label: str, value: str, sub: str = ""):
    st.markdown(
        f'<div class="ps-stat"><div class="lbl">{html.escape(label)}</div>'
        f'<div class="val">{html.escape(value)}</div>'
        f'<div class="sub">{html.escape(sub)}</div></div>',
        unsafe_allow_html=True,
    )


def pill(text: str, kind: str = "no") -> str:
    return f'<span class="ps-pill {kind}">{html.escape(text)}</span>'


def disclaimer(text: str):
    st.markdown(f'<div class="ps-disclaimer"><b>Note</b>{html.escape(text)}</div>', unsafe_allow_html=True)


def stage_gallery(stages: dict, cols: int = 4):
    items = list(stages.items())
    for i in range(0, len(items), cols):
        row = st.columns(cols)
        for col, (name, img) in zip(row, items[i:i + cols]):
            with col:
                st.image(img, caption=name, width="stretch")


PHOTO_TIPS = (
    "**Capture guidelines:** open palm facing the lens · fingers upward and slightly separated · "
    "plain contrasting background · even lighting without flash · entire hand inside the frame."
)


def image_input(label: str, key: str, help_text: str = ""):
    """Upload OR webcam capture with a Remove button. Returns raw bytes or None."""
    ver_key = f"{key}_ver"
    ver = st.session_state.get(ver_key, 0)
    mode = st.radio(label, ["Upload", "Camera"], horizontal=True, key=f"{key}_mode", help=help_text)
    if mode == "Upload":
        f = st.file_uploader(
            "JPG / JPEG / PNG",
            type=["jpg", "jpeg", "png"],
            key=f"{key}_file_{ver}",
            label_visibility="collapsed",
        )
    else:
        f = st.camera_input("Capture palm", key=f"{key}_cam_{ver}", label_visibility="collapsed")
    if f is not None:
        if st.button("Remove image", key=f"{key}_remove_{ver}"):
            st.session_state[ver_key] = ver + 1
            st.rerun()
        return f.getvalue()
    return None


def multi_palm_input(key_prefix: str, min_photos: int = 3) -> list[tuple[str, bytes]]:
    """Multi-photo Upload + Camera capture with per-image and bulk Remove controls."""
    up_ver_key = f"{key_prefix}_up_ver"
    cam_ver_key = f"{key_prefix}_cam_ver"
    caps_key = f"{key_prefix}_caps"
    up_ver = st.session_state.get(up_ver_key, 0)
    cam_ver = st.session_state.get(cam_ver_key, 0)
    caps: list[bytes] = st.session_state.setdefault(caps_key, [])

    tab_up, tab_cam = st.tabs(["Upload photos", "Use camera"])
    with tab_up:
        files = st.file_uploader(
            f"Upload {min_photos}-5 photos",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=True,
            label_visibility="collapsed",
            key=f"{key_prefix}_files_{up_ver}",
        )
        if files:
            if st.button("Remove uploaded photos", key=f"{key_prefix}_clr_up_{up_ver}"):
                st.session_state[up_ver_key] = up_ver + 1
                st.rerun()
    with tab_cam:
        shot = st.camera_input("Capture", label_visibility="collapsed", key=f"{key_prefix}_cam_{cam_ver}")
        c1, c2 = st.columns(2)
        if c1.button("Add this capture", disabled=shot is None, width="stretch", key=f"{key_prefix}_add_cap"):
            caps.append(shot.getvalue())
            st.session_state[cam_ver_key] = cam_ver + 1
            st.rerun()
        if c2.button("Clear all captures", disabled=not caps, width="stretch", key=f"{key_prefix}_clr_cap"):
            st.session_state[caps_key] = []
            st.session_state[cam_ver_key] = cam_ver + 1
            st.rerun()

        if caps:
            st.caption(f"Captured photos: {len(caps)}")
            cols = st.columns(min(len(caps), 4))
            for idx, img_bytes in enumerate(caps):
                with cols[idx % len(cols)]:
                    st.image(img_bytes, caption=f"Capture {idx + 1}", width="stretch")
                    if st.button("Remove", key=f"{key_prefix}_rm_cap_{idx}", width="stretch"):
                        caps.pop(idx)
                        st.rerun()
        else:
            st.caption("Captured photos: 0")

    images = [(f.name, f.getvalue()) for f in (files or [])]
    images += [(f"camera_{i + 1}.png", b) for i, b in enumerate(st.session_state.get(caps_key, []))]
    return images


def page_link_to(page_key: str, label: str, width: str = "stretch"):
    """Render a st.page_link to a named st.Page registered in app.py."""
    page = st.session_state.get("_pages", {}).get(page_key)
    if page is not None:
        st.page_link(page, label=label, width=width)

def page_transition(slug: str):
    """Replay a short enter animation + top progress bar whenever the page changes.

    The keyframe name includes the page slug, so the animation restarts only on navigation,
    not on every button click inside the same page.
    """
    name = "ps-enter-" + "".join(ch if ch.isalnum() else "-" for ch in (slug or "home"))
    st.markdown(
        f"<style>@keyframes {name} {{ from {{ opacity: 0; }}"
        f" to {{ opacity: 1; }} }}"
        f"[data-testid='stMainBlockContainer'] {{ animation: {name} .4s cubic-bezier(.2,.7,.2,1) both; }}</style>"
        f"<div class='ps-topbar' style='animation-name: ps-topbar'></div>",
        unsafe_allow_html=True,
    )


def auth_overlay(kind: str, name: str = ""):
    """Brief full-screen confirmation after signing in or out. Fades out on its own."""
    if kind == "in":
        t1, t2, cls = "Verified", f"Welcome, {html.escape(name)}", ""
    else:
        t1, t2, cls = "Session ended", "Signed out", " out"
    st.markdown(
        f"<div class='ps-fx{cls}'><div class='ps-fx-box'>"
        "<svg viewBox='0 0 64 64'>"
        "<circle class='ring' cx='32' cy='32' r='28'/><circle class='arc' cx='32' cy='32' r='28'/>"
        "<path class='tick' d='M22 33l7 7 13-15'/></svg>"
        f"<div class='t1'>{t1}</div><div class='t2'>{t2}</div></div></div>",
        unsafe_allow_html=True,
    )
