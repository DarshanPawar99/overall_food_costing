"""App-wide CSS styles for the Streamlit frontend.

Design language — Pulse / OP Lens visual design system:
a clean, professional light theme. Light gray page canvas with content
on white cards, Figtree typography throughout, warm brand-yellow
primary actions, brand-blue links and information, and the shared
status palette (green / orange / red / blue) for meaning — never
decoration. Tables use a near-black header with white text and
alternating white / light-gray rows so they stay scannable.

Tokens live in :root; every colour below derives from them. Editing the
palette is a one-stop change at the top.
"""

STYLES = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Figtree:wght@300;400;500;600;700;800&display=swap');

    /* ================================================================
       DESIGN TOKENS  —  Pulse / OP Lens palette
       ================================================================ */
    :root {
        --ground:        #F5F5F5;  /* page background                    */
        --surface:       #FFFFFF;  /* cards / panels                     */
        --surface-2:     #F9F9F9;  /* alternate rows, sunk areas         */
        --elevated:      #EBF3FF;  /* selected / hover highlight (blue)  */
        --border:        #E5E5E5;  /* standard border                    */
        --border-strong: #AEAEAE;  /* subtle dividers                    */
        --border-active: #131313;  /* focused input borders              */

        --text:          #131313;  /* primary text                       */
        --text-2:        #414141;  /* secondary text                     */
        --text-3:        #777777;  /* tertiary text / hints              */
        --text-muted:    #AEAEAE;  /* disabled text                      */
        --text-inverse:  #FFFFFF;  /* text on dark headers / nav         */

        --brand-yellow:      #FEBF34;  /* primary actions                */
        --brand-yellow-deep: #E3A81F;  /* primary hover / pressed        */
        --brand-yellow-soft: #FFF6E3;  /* light yellow background        */
        --brand-blue:        #0D6EFD;  /* links, info, interactive       */
        --brand-blue-deep:   #0A58CA;  /* link hover                     */
        --brand-blue-soft:   #EBF3FF;  /* light blue background          */
        --brand-purple:      #6F42C1;  /* special emphasis               */

        --success:      #1AA45B;  --success-soft: #E5FFF1;
        --warning:      #F78D00;  --warning-soft: #FFF5E8;
        --error:        #FA1024;  --error-soft:   #FFE7E9;
        --info:         #0D6EFD;  --info-soft:    #EBF3FF;

        --nav-deep:  #031633;  /* side navigation gradient start        */
        --nav-blue:  #084298;  /* side navigation gradient end          */

        --font-body: 'Figtree', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        --font-display: 'Figtree', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        --font-mono: 'Figtree', ui-monospace, 'Menlo', monospace;

        --radius-sm: 7px;
        --radius-md: 11px;
        --radius-lg: 16px;
        --radius-xl: 22px;
        --shadow-sm: 0 1px 2px rgba(19,19,19,0.06);
        --shadow-md: 0 4px 14px rgba(19,19,19,0.08);
        --shadow-lg: 0 16px 44px rgba(19,19,19,0.16);
        --glow:      0 0 24px rgba(254,191,52,0.35);
        --transition: all 0.18s cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* ================================================================
       GLOBAL
       ================================================================ */
    .stApp {
        background: var(--ground);
        color: var(--text);
        font-family: var(--font-body);
        -webkit-font-smoothing: antialiased;
    }
    .block-container {
        padding: 3.6rem 2rem 2rem;
        max-width: 1400px;
    }
    [data-testid="stMarkdownContainer"] p { color: var(--text-2); }
    a { color: var(--brand-blue); }
    a:hover { color: var(--brand-blue-deep); }

    /* Tabular numerals wherever money or counts appear */
    .metric-value, .cost-value, .qty-value, .cost-pill, .qty-pill,
    .stNumberInput input,
    [data-testid="stMetricValue"], [data-testid="stMetricDelta"] {
        font-family: var(--font-body) !important;
        font-feature-settings: "tnum" 1, "zero" 1;
        font-variant-numeric: tabular-nums;
    }

    /* Light scrollbars */
    ::-webkit-scrollbar { width: 11px; height: 11px; }
    ::-webkit-scrollbar-track { background: var(--ground); }
    ::-webkit-scrollbar-thumb {
        background: #CFCFCF; border-radius: 99px;
        border: 2px solid var(--ground);
    }
    ::-webkit-scrollbar-thumb:hover { background: var(--border-strong); }

    /* Keyboard focus — brand-blue ring everywhere */
    *:focus-visible {
        outline: 2px solid var(--brand-blue) !important;
        outline-offset: 2px !important;
        border-radius: var(--radius-sm);
    }

    /* ================================================================
       STREAMLIT HEADER / TOOLBAR
       ================================================================ */
    header[data-testid="stHeader"] {
        background: rgba(255,255,255,0.88) !important;
        backdrop-filter: blur(8px);
        border-bottom: 1px solid var(--border) !important;
    }
    [data-testid="stToolbar"] button,
    [data-testid="stToolbar"] a { color: var(--text-3) !important; }
    [data-testid="stToolbar"] button:hover,
    [data-testid="stToolbar"] a:hover { color: var(--text) !important; }
    [data-testid="collapsedControl"] button,
    [data-testid="stSidebarCollapsedControl"] button { color: var(--text-2) !important; }
    [data-testid="collapsedControl"] button:hover,
    [data-testid="stSidebarCollapsedControl"] button:hover { color: var(--text) !important; }
    footer, .stDeployButton,
    [data-testid="stDecoration"] { display: none !important; }
    ._profileContainer_gzau3_53,
    [data-testid="manage-app-button"] { display: none !important; }

    /* ================================================================
       SIDEBAR  —  deep blue navigation panel, white text
       ================================================================ */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, var(--nav-deep) 0%, var(--nav-blue) 100%) !important;
        border-right: 1px solid var(--nav-deep) !important;
    }
    [data-testid="stSidebar"][aria-expanded="true"] {
        min-width: 300px !important; max-width: 300px !important;
    }
    [data-testid="stSidebar"] > div:first-child { padding-top: 4rem !important; }
    [data-testid="stSidebar"] label {
        color: rgba(255,255,255,0.75) !important;
        font-size: 0.74rem !important; font-weight: 600 !important;
        letter-spacing: 0.04em; text-transform: uppercase;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: rgba(255,255,255,0.85);
    }
    [data-testid="stSidebar"] hr { border-color: rgba(255,255,255,0.16) !important; }
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"],
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
        color: rgba(255,255,255,0.6) !important;
    }

    .sidebar-brand {
        padding: 0.25rem 0 1.4rem;
        border-bottom: 1px solid rgba(255,255,255,0.16);
        margin-bottom: 1.4rem;
    }
    .sidebar-brand-row { display: flex; align-items: center; gap: 0.7rem; }
    .sidebar-brand-icon {
        width: 40px; height: 40px; border-radius: var(--radius-md);
        background: linear-gradient(140deg, var(--brand-yellow), var(--brand-yellow-deep));
        display: flex; align-items: center; justify-content: center;
        font-size: 1.25rem; flex-shrink: 0; box-shadow: var(--glow);
    }
    .sidebar-brand h2 {
        margin: 0; font-family: var(--font-display);
        font-size: 1.3rem; color: var(--text-inverse);
        font-weight: 700; letter-spacing: -0.2px; line-height: 1.1;
    }
    .sidebar-brand p {
        margin: 2px 0 0; font-size: 0.68rem; color: rgba(255,255,255,0.65);
        font-weight: 500; letter-spacing: 0.08em; text-transform: uppercase;
    }

    .user-chip {
        display: flex; align-items: center; gap: 0.6rem;
        padding: 0.6rem 0.7rem; background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.18); border-radius: var(--radius-md);
        margin-bottom: 0.75rem;
    }
    .user-avatar {
        width: 32px; height: 32px; border-radius: 50%;
        background: linear-gradient(140deg, var(--brand-yellow), var(--brand-yellow-deep));
        display: flex; align-items: center; justify-content: center;
        font-size: 0.74rem; font-weight: 700; color: #131313; flex-shrink: 0;
    }
    .user-chip-info { flex: 1; min-width: 0; }
    .user-chip-name {
        font-size: 0.82rem; font-weight: 600; color: var(--text-inverse);
        white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }
    .user-chip-role {
        font-size: 0.64rem; color: rgba(255,255,255,0.65);
        text-transform: uppercase; letter-spacing: 0.05em; font-weight: 600;
    }

    /* Sidebar inputs sit on the dark nav — keep them white cards */
    [data-testid="stSidebar"] .stSelectbox [data-baseweb="select"] > div,
    [data-testid="stSidebar"] .stTextInput input,
    [data-testid="stSidebar"] .stNumberInput input,
    [data-testid="stSidebar"] .stDateInput input {
        background-color: #FFFFFF !important;
        border-color: #FFFFFF !important;
        color: var(--text) !important;
        -webkit-text-fill-color: var(--text) !important;
    }
    [data-testid="stSidebar"] .stButton > button:not([kind="primary"]) {
        background: rgba(255,255,255,0.10) !important;
        color: var(--text-inverse) !important;
        border: 1px solid rgba(255,255,255,0.30) !important;
    }
    [data-testid="stSidebar"] .stButton > button:not([kind="primary"]):hover {
        background: rgba(255,255,255,0.20) !important;
        border-color: var(--brand-yellow) !important;
        color: var(--text-inverse) !important;
    }

    /* ================================================================
       PAGE HEADER
       ================================================================ */
    .page-title {
        font-family: var(--font-display);
        font-size: 1.5rem; font-weight: 600; color: var(--text);
        margin: 0; letter-spacing: -0.4px; line-height: 1.15;
    }
    .page-subtitle {
        font-size: 0.84rem; color: var(--text-3); margin: 0.3rem 0 0;
        font-weight: 400;
    }
    .plan-source-badge { font-family: var(--font-body); }

    /* ================================================================
       METRIC CARDS  (custom .metric-card grid)
       ================================================================ */
    .metrics-grid {
        display: grid; grid-template-columns: repeat(4, 1fr);
        gap: 0.8rem; margin-bottom: 1.75rem;
    }
    .metric-card {
        background: var(--surface); border: 1px solid var(--border);
        border-radius: var(--radius-lg); padding: 1rem 1.15rem;
        position: relative; overflow: hidden; transition: var(--transition);
        box-shadow: var(--shadow-sm);
    }
    .metric-card:hover {
        border-color: var(--border-strong);
        transform: translateY(-2px); box-shadow: var(--shadow-md);
    }
    .metric-card::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px;
    }
    .metric-card:nth-child(1)::before { background: var(--brand-yellow); }
    .metric-card:nth-child(2)::before { background: var(--brand-blue); }
    .metric-card:nth-child(3)::before { background: var(--success); }
    .metric-card:nth-child(4)::before { background: var(--brand-purple); }
    .metric-label {
        font-size: 0.64rem; color: var(--text-3);
        text-transform: uppercase; letter-spacing: 0.07em;
        font-weight: 600; margin-bottom: 0.35rem;
    }
    .metric-value {
        font-size: 1.55rem; font-weight: 700; color: var(--text);
        letter-spacing: -0.5px; line-height: 1;
    }

    /* ================================================================
       MENU TABLE  —  the hero
       ================================================================ */
    .menu-table-wrap {
        border: 1px solid var(--border); border-radius: var(--radius-lg);
        overflow: hidden; box-shadow: var(--shadow-md); background: var(--surface);
    }
    .menu-table { width: 100%; border-collapse: collapse; font-size: 0.82rem; }
    .menu-table thead th {
        background: var(--text); color: var(--text-inverse);
        padding: 0.8rem 0.85rem; text-align: center; font-weight: 600;
        font-size: 0.76rem; border-bottom: 1px solid var(--text);
        border-right: 1px solid rgba(255,255,255,0.14);
    }
    .menu-table thead th:first-child {
        text-align: left; min-width: 120px; background: var(--text);
    }
    .menu-table thead th:last-child { border-right: none; }
    .day-label {
        display: block; color: var(--text-inverse); font-weight: 700;
        font-size: 0.82rem; margin-bottom: 5px;
    }
    .theme-tag {
        display: inline-flex; align-items: center; gap: 4px;
        padding: 2px 9px; border-radius: 99px;
        font-size: 0.6rem; font-weight: 700;
        text-transform: uppercase; letter-spacing: 0.04em; line-height: 1.6;
    }
    .menu-table tbody td {
        padding: 0.75rem 0.9rem;
        border-bottom: 1px solid var(--border);
        border-right: 1px solid var(--border);
        color: var(--text-2); background: var(--surface);
        vertical-align: top; transition: background 0.15s ease;
    }
    .menu-table tbody tr:nth-child(even) td { background: var(--surface-2); }
    .menu-table tbody td:first-child {
        font-weight: 600; color: var(--text-2); background: var(--surface-2);
        font-size: 0.72rem; white-space: nowrap; min-width: 120px;
        text-transform: uppercase; letter-spacing: 0.04em; vertical-align: middle;
        border-right: 1px solid var(--border);
    }
    .menu-table tbody td:last-child { border-right: none; }
    .menu-table tbody tr:last-child td { border-bottom: none; }
    .menu-table tbody tr:hover td { background: var(--brand-blue-soft); }
    .menu-table tbody tr:hover td:first-child { background: var(--brand-blue-soft); }

    .item-name {
        color: var(--text); font-weight: 600; font-size: 0.84rem;
        line-height: 1.3;
    }
    .color-pill {
        display: inline-block; margin-left: 5px; padding: 1px 7px;
        border-radius: 99px; font-size: 0.6rem; font-weight: 700;
    }
    .cell-empty { color: var(--text-muted); font-size: 0.84rem; }

    /* Cost & quantity pills (second line of a cell) */
    .item-cost-row { display: flex; align-items: center; gap: 6px; margin-top: 7px; }
    .qty-pill {
        display: inline-flex; align-items: center;
        padding: 2px 8px; border-radius: 6px;
        font-size: 0.64rem; font-weight: 600; letter-spacing: 0.01em;
        background: #EFEFEF; color: var(--text-2);
    }
    .cost-pill {
        display: inline-flex; align-items: center;
        padding: 2px 8px; border-radius: 6px;
        font-size: 0.66rem; font-weight: 700; letter-spacing: 0.01em;
        background: var(--brand-yellow-soft); color: #9A6A00;
    }

    /* Plate-cost / qty footer rows */
    .menu-table tbody .cost-footer-row td {
        background: var(--brand-yellow-soft) !important;
        vertical-align: middle !important;
        padding: 0.8rem 0.9rem !important;
    }
    .menu-table tbody .cost-footer-row.cost-footer-first td {
        border-top: 2px solid var(--brand-yellow) !important;
    }
    .menu-table tbody .cost-footer-row:hover td { background: var(--brand-yellow-soft) !important; }
    .cost-footer-label {
        font-size: 0.68rem !important; font-weight: 700 !important;
        color: var(--text-2) !important;
        text-transform: uppercase; letter-spacing: 0.05em; white-space: nowrap;
    }
    .cost-footer-value {
        text-align: center; font-weight: 700 !important; font-size: 0.92rem !important;
    }
    .cost-footer-row .cost-value { color: var(--success) !important; }
    .cost-footer-row .qty-value  { color: var(--text-2) !important; }

    /* ================================================================
       POOL WARNINGS / EMPTY STATE / CHANGES LOG
       ================================================================ */
    .pool-warn-bar {
        display: flex; align-items: center; gap: 0.5rem;
        padding: 0.65rem 1rem; margin-bottom: 0.6rem;
        background: var(--warning-soft);
        border: 1px solid rgba(247,141,0,0.35);
        border-radius: var(--radius-md); font-size: 0.8rem; color: #B36800;
    }

    .empty-state {
        text-align: center; padding: 5rem 2rem;
        border: 1.5px dashed var(--border-strong);
        border-radius: var(--radius-xl); margin: 3rem auto; max-width: 520px;
        background: linear-gradient(180deg, var(--brand-yellow-soft), transparent);
    }
    .empty-icon {
        width: 68px; height: 68px; margin: 0 auto 1.1rem; border-radius: 50%;
        background: linear-gradient(140deg, var(--brand-yellow), var(--brand-yellow-deep));
        display: flex; align-items: center; justify-content: center;
        font-size: 1.7rem; box-shadow: var(--glow);
    }
    .empty-state h3 {
        color: var(--text); margin: 0 0 0.45rem;
        font-family: var(--font-display); font-size: 1.25rem; font-weight: 700;
    }
    .empty-state p { color: var(--text-3); font-size: 0.86rem; margin: 0; line-height: 1.6; }

    .log-entry {
        padding: 0.45rem 0.8rem; background: var(--surface-2);
        border-left: 3px solid var(--brand-yellow);
        border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
        margin-bottom: 0.35rem; font-size: 0.78rem; color: var(--text-2);
        animation: fadeInUp 0.18s ease-out;
    }
    .log-entry.log-diff { display: flex; align-items: center; gap: 0.45rem; flex-wrap: wrap; }
    .log-day {
        color: var(--text); font-weight: 600;
        font-size: 0.74rem; letter-spacing: 0.02em;
    }
    .log-slot {
        color: var(--text-3); font-weight: 600;
        font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.04em;
    }
    .log-sep { color: var(--text-muted); font-size: 0.72rem; }
    .log-old {
        color: var(--text-3); text-decoration: line-through;
        text-decoration-color: rgba(250,16,36,0.5); font-size: 0.78rem;
    }
    .log-arrow { color: var(--brand-blue); font-weight: 700; padding: 0 2px; }
    .log-new { color: var(--success); font-weight: 600; font-size: 0.8rem; }
    .regen-day-header {
        font-weight: 700; font-size: 0.82rem; color: var(--text);
        margin-bottom: 0.3rem; display: flex; align-items: center; gap: 0.4rem;
    }

    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(3px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    .menu-table-wrap, .metrics-grid { animation: fadeInUp 0.24s ease-out; }

    /* ================================================================
       STREAMLIT COMPONENTS
       ================================================================ */

    /* --- BUTTONS --- */
    .stButton > button,
    .stFormSubmitButton > button,
    .stDownloadButton > button,
    button[data-testid="baseButton-secondary"],
    button[data-testid="baseButton-primary"],
    button[data-testid="baseButton-minimal"] {
        border-radius: var(--radius-sm) !important;
        font-weight: 600 !important;
        font-size: 0.82rem !important;
        letter-spacing: 0.01em;
        transition: var(--transition) !important;
    }
    /* Primary — brand yellow, dark text */
    .stButton > button[kind="primary"],
    .stFormSubmitButton > button,
    button[data-testid="baseButton-primary"],
    button[data-testid="stBaseButton-primary"],
    button[data-testid="stBaseButton-primaryFormSubmit"] {
        background: var(--brand-yellow) !important;
        border: none !important;
        color: #131313 !important;
        box-shadow: 0 2px 10px rgba(254,191,52,0.35) !important;
    }
    .stButton > button[kind="primary"] p,
    .stFormSubmitButton > button p,
    button[data-testid="stBaseButton-primary"] p,
    button[data-testid="stBaseButton-primaryFormSubmit"] p {
        color: #131313 !important;
    }
    .stButton > button[kind="primary"]:hover,
    .stFormSubmitButton > button:hover,
    button[data-testid="baseButton-primary"]:hover,
    button[data-testid="stBaseButton-primary"]:hover,
    button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
        background: var(--brand-yellow-deep) !important;
        box-shadow: 0 6px 20px rgba(254,191,52,0.5) !important;
        transform: translateY(-1px);
    }
    /* Secondary — white card with border */
    .stButton > button:not([kind="primary"]),
    .stDownloadButton > button,
    button[data-testid="baseButton-secondary"],
    button[data-testid="stBaseButton-secondary"] {
        background: var(--surface) !important;
        color: var(--text) !important;
        border: 1px solid var(--border-strong) !important;
    }
    .stButton > button:not([kind="primary"]):hover,
    .stDownloadButton > button:hover,
    button[data-testid="baseButton-secondary"]:hover {
        background: var(--brand-blue-soft) !important;
        color: var(--text) !important;
        border-color: var(--brand-blue) !important;
    }

    /* --- INPUTS --- */
    input, textarea, select,
    .stTextInput input, .stNumberInput input, .stDateInput input,
    .stTextArea textarea,
    [data-baseweb="input"] input, [data-baseweb="base-input"] input,
    [data-baseweb="textarea"] textarea {
        background-color: var(--surface) !important;
        border-color: var(--border) !important;
        color: var(--text) !important;
        -webkit-text-fill-color: var(--text) !important;
        border-radius: var(--radius-sm) !important;
        caret-color: var(--brand-blue) !important;
    }
    .stSelectbox [data-baseweb="select"],
    .stSelectbox [data-baseweb="select"] > div,
    .stMultiSelect [data-baseweb="select"],
    .stMultiSelect [data-baseweb="select"] > div {
        background-color: var(--surface) !important;
        border-color: var(--border) !important;
        border-radius: var(--radius-sm) !important;
    }
    .stSelectbox [data-baseweb="select"] span,
    .stSelectbox [data-baseweb="select"] [data-testid="stMarkdownContainer"],
    .stMultiSelect [data-baseweb="select"] span,
    [data-baseweb="select"] .css-1dimb5e-singleValue {
        color: var(--text) !important;
        -webkit-text-fill-color: var(--text) !important;
    }
    .stSelectbox svg, .stMultiSelect svg, [data-baseweb="select"] svg { fill: var(--text-3) !important; }
    input::placeholder, textarea::placeholder,
    [data-baseweb="input"] input::placeholder {
        color: var(--text-muted) !important;
        -webkit-text-fill-color: var(--text-muted) !important;
        opacity: 1 !important;
    }
    [data-baseweb="popover"], [data-baseweb="menu"],
    [data-baseweb="popover"] ul, [data-baseweb="menu"] ul,
    [data-baseweb="popover"] > div, [role="listbox"] {
        background: var(--surface) !important;
        background-color: var(--surface) !important;
        border-color: var(--border) !important;
    }
    [data-baseweb="menu"] li, [role="option"] { color: var(--text) !important; background: transparent !important; }
    [data-baseweb="menu"] li:hover, [role="option"]:hover,
    [role="option"][aria-selected="true"] { background: var(--brand-blue-soft) !important; }
    input:focus, textarea:focus,
    [data-baseweb="input"]:focus-within,
    [data-baseweb="select"]:focus-within {
        border-color: var(--border-active) !important;
        box-shadow: 0 0 0 2px rgba(13,110,253,0.25) !important;
    }
    .stTextInput button, [data-baseweb="input"] button {
        color: var(--text-3) !important; background: transparent !important;
    }
    .stTextInput button:hover, [data-baseweb="input"] button:hover { color: var(--text) !important; }
    .stTextInput label, .stNumberInput label, .stDateInput label,
    .stTextArea label, .stSelectbox label, .stMultiSelect label,
    .stSlider label, .stCheckbox label, .stRadio label { color: var(--text-2) !important; }

    /* Multiselect chips (regenerate picker) */
    .stMultiSelect [data-baseweb="tag"] {
        background: var(--brand-blue-soft) !important;
        border: 1px solid rgba(13,110,253,0.35) !important;
    }
    .stMultiSelect [data-baseweb="tag"] span { color: var(--brand-blue-deep) !important; }

    /* --- SLIDER --- */
    .stSlider [data-baseweb="slider"] [role="slider"] { background: var(--brand-blue) !important; }
    .stSlider [data-baseweb="slider"] > div > div { background: var(--brand-blue) !important; }
    .stSlider > div > div > div { color: var(--text) !important; }

    /* --- TABS (cost dialog) --- */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px; border-bottom: 1px solid var(--border);
    }
    .stTabs [data-baseweb="tab"] {
        color: var(--text-3) !important;
        font-weight: 600 !important; font-size: 0.86rem !important;
        background: transparent !important;
        padding: 0.5rem 0.9rem;
    }
    .stTabs [data-baseweb="tab"]:hover { color: var(--text) !important; }
    .stTabs [data-baseweb="tab"][aria-selected="true"] { color: var(--brand-blue) !important; }
    .stTabs [data-baseweb="tab-highlight"],
    .stTabs [data-baseweb="tab-border"] { background: var(--brand-blue) !important; }

    /* --- METRICS (cost panel) --- */
    [data-testid="stMetric"] {
        background: var(--surface); border: 1px solid var(--border);
        border-radius: var(--radius-md); padding: 0.8rem 1rem;
        box-shadow: var(--shadow-sm);
    }
    [data-testid="stMetricLabel"] p,
    [data-testid="stMetricLabel"] {
        color: var(--text-3) !important;
        font-size: 0.68rem !important; font-weight: 600 !important;
        text-transform: uppercase; letter-spacing: 0.05em;
    }
    [data-testid="stMetricValue"] {
        color: var(--text) !important;
        font-weight: 700 !important; font-size: 1.5rem !important;
        letter-spacing: -0.5px;
    }

    /* --- DIVIDER --- */
    hr, [data-testid="stDivider"] hr {
        border-color: var(--border) !important; opacity: 1;
    }

    /* --- EXPANDERS --- */
    .stExpander { border-color: var(--border) !important; }
    div[data-testid="stExpander"] details {
        background: var(--surface) !important;
        border: 1px solid var(--border) !important;
        border-radius: var(--radius-md) !important;
    }
    div[data-testid="stExpander"] summary span { color: var(--text-2) !important; font-weight: 600 !important; }
    div[data-testid="stExpander"] summary:hover span { color: var(--text) !important; }

    /* --- ALERTS  (st.error / warning / success / info) --- */
    .stAlert { border-radius: var(--radius-md) !important; border: 1px solid var(--border) !important; }
    .stAlert p, .stAlert div, .stAlert span { color: var(--text) !important; }

    /* --- DIALOG (Overall Estimated Cost modal) --- */
    div[role="dialog"], [data-testid="stDialog"] > div > div {
        background: var(--surface) !important;
        border: 1px solid var(--border) !important;
        border-radius: var(--radius-lg) !important;
        box-shadow: var(--shadow-lg) !important;
    }
    div[role="dialog"] h1, div[role="dialog"] h2, div[role="dialog"] h3 {
        font-family: var(--font-display); color: var(--text); font-weight: 700;
    }

    /* --- CAPTIONS / SPINNER --- */
    [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {
        color: var(--text-3) !important;
    }
    .stSpinner > div { border-top-color: var(--brand-yellow) !important; color: var(--text-2) !important; }
    .stToast { background: var(--text) !important; color: var(--text-inverse) !important; }

    /* ================================================================
       RESPONSIVE & MOTION
       ================================================================ */
    @media (max-width: 768px) {
        .metrics-grid { grid-template-columns: repeat(2, 1fr); }
        .block-container { padding: 3.5rem 1rem 1rem; }
        .menu-table { font-size: 0.75rem; }
        .page-title { font-size: 1.3rem; }
    }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: 0.001ms !important;
            transition-duration: 0.001ms !important;
        }
    }
</style>
"""
