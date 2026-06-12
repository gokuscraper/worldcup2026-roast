import streamlit as st

from i18n import _
from lib.sidebar import render_sidebar
from lib.match_data import TEAM_NAMES_CN, VENUE_NAMES_CN

_TEAM_FLAGS = {
    "KOR": "🇰🇷", "CZE": "🇨🇿",
    "USA": "🇺🇸", "CAN": "🇨🇦", "MEX": "🇲🇽",
    "BRA": "🇧🇷", "ARG": "🇦🇷", "COL": "🇨🇴", "URU": "🇺🇾", "ECU": "🇪🇨",
    "PER": "🇵🇪", "CHI": "🇨🇱", "PAR": "🇵🇾", "VEN": "🇻🇪",
    "ENG": "🇬🇧", "FRA": "🇫🇷", "GER": "🇩🇪", "ESP": "🇪🇸",
    "NED": "🇳🇱", "POR": "🇵🇹", "BEL": "🇧🇪", "CRO": "🇭🇷",
    "SRB": "🇷🇸", "SUI": "🇨🇭", "DEN": "🇩🇰", "SWE": "🇸🇪",
    "NOR": "🇳🇴", "POL": "🇵🇱", "UKR": "🇺🇦", "AUT": "🇦🇹",
    "SCO": "🏴󠁧󠁢󠁳󠁣󠁴󠁿", "WAL": "🏴󠁧󠁢󠁷󠁬󠁳󠁿",
    "JPN": "🇯🇵", "AUS": "🇦🇺", "KSA": "🇸🇦", "IRN": "🇮🇷",
    "QAT": "🇶🇦", "UZB": "🇺🇿", "IRQ": "🇮🇶", "JOR": "🇯🇴",
    "MAR": "🇲🇦", "SEN": "🇸🇳", "NGA": "🇳🇬", "EGY": "🇪🇬",
    "TUN": "🇹🇳", "CMR": "🇨🇲", "GHA": "🇬🇭", "CIV": "🇨🇮",
    "RSA": "🇿🇦", "COD": "🇨🇩",
    "CRC": "🇨🇷", "JAM": "🇯🇲", "HON": "🇭🇳", "PAN": "🇵🇦",
    "HAI": "🇭🇹", "CUW": "🇨🇼",
    "NZL": "🇳🇿", "BIH": "🇧🇦",
    "ITA": "🇮🇹", "TUR": "🇹🇷",
    # Chinese names (from TEAM_NAMES_CN, for CCTV data)
    "韩国": "🇰🇷", "捷克": "🇨🇿",
    "美国": "🇺🇸", "加拿大": "🇨🇦", "墨西哥": "🇲🇽",
    "巴西": "🇧🇷", "阿根廷": "🇦🇷", "哥伦比亚": "🇨🇴", "乌拉圭": "🇺🇾",
    "厄瓜多尔": "🇪🇨", "秘鲁": "🇵🇪", "智利": "🇨🇱", "巴拉圭": "🇵🇾",
    "英格兰": "🇬🇧", "法国": "🇫🇷", "德国": "🇩🇪", "西班牙": "🇪🇸",
    "荷兰": "🇳🇱", "葡萄牙": "🇵🇹", "比利时": "🇧🇪", "克罗地亚": "🇭🇷",
    "塞尔维亚": "🇷🇸", "瑞士": "🇨🇭", "丹麦": "🇩🇰", "瑞典": "🇸🇪",
    "挪威": "🇳🇴", "波兰": "🇵🇱", "乌克兰": "🇺🇦", "奥地利": "🇦🇹",
    "苏格兰": "🏴󠁧󠁢󠁳󠁣󠁴󠁿", "威尔士": "🏴󠁧󠁢󠁷󠁬󠁳󠁿",
    "日本": "🇯🇵", "澳大利亚": "🇦🇺", "沙特阿拉伯": "🇸🇦", "伊朗": "🇮🇷",
    "卡塔尔": "🇶🇦", "乌兹别克斯坦": "🇺🇿",
    "摩洛哥": "🇲🇦", "塞内加尔": "🇸🇳", "尼日利亚": "🇳🇬", "埃及": "🇪🇬",
    "突尼斯": "🇹🇳", "喀麦隆": "🇨🇲", "加纳": "🇬🇭", "科特迪瓦": "🇨🇮",
    "南非": "🇿🇦",
    "哥斯达黎加": "🇨🇷", "牙买加": "🇯🇲", "巴拿马": "🇵🇦",
    "新西兰": "🇳🇿", "波黑": "🇧🇦",
    "意大利": "🇮🇹", "土耳其": "🇹🇷",
}


def _flag_of(team_abbr, home, away):
    if team_abbr == home.abbreviation:
        return _TEAM_FLAGS.get(home.abbreviation, team_abbr)
    if team_abbr == away.abbreviation:
        return _TEAM_FLAGS.get(away.abbreviation, team_abbr)
    if team_abbr == home.name:
        return _TEAM_FLAGS.get(home.name, team_abbr)
    if team_abbr == away.name:
        return _TEAM_FLAGS.get(away.name, team_abbr)
    return _TEAM_FLAGS.get(team_abbr, team_abbr)


render_sidebar()

match_id = st.session_state.get("selected_match_id")
if not match_id:
    st.warning(_("warn_no_match"))
    st.page_link("streamlit_app.py", label=_("goto_home"), use_container_width=True)
    st.stop()

is_cn = st.session_state.get("lang", "zh") == "zh"


@st.cache_data(ttl=600, show_spinner=False)
def get_match_detail(eid: str):
    from lib.match_data import fetch_match_detail
    return fetch_match_detail(eid)


@st.cache_data(ttl=600, show_spinner=False)
def get_match_detail_cn(eid: str):
    from lib.match_data import fetch_match_detail_cn, fetch_all_matches

    return fetch_match_detail_cn(eid, fetch_all_matches())

with st.spinner(_("loading_match_detail")):
    detail = get_match_detail_cn(match_id) if is_cn else get_match_detail(match_id)

if detail is None:
    st.error("Failed to load match data")
    st.page_link("streamlit_app.py", label=_("goto_home"), use_container_width=True)
    st.stop()

h, a = detail.home, detail.away

st.markdown(
    f"<h1 style='margin-bottom:0;text-align:center;'>{h.name} vs {a.name}</h1>",
    unsafe_allow_html=True,
)
venue_label = VENUE_NAMES_CN.get(detail.venue, detail.venue) if is_cn else detail.venue
stage_label = {
    "Group Stage": "stage_group", "Round of 32": "stage_round_32",
    "Round of 16": "stage_round_16", "Quarterfinal": "stage_quarter",
    "Semifinal": "stage_semi", "Final": "stage_final", "Third Place": "stage_third",
}.get(detail.stage)
stage_label = _(stage_label) if stage_label else detail.stage
st.caption(f"{stage_label} · {venue_label} · {detail.date_str}")

st.divider()

col_l, col_m, col_r = st.columns([2, 1, 2])
with col_l:
    st.markdown(
        "<div style='text-align:right;'>"
        + (f"<img src='{h.logo}' width='80'>" if h.logo else "")
        + f"<div style='font-weight:700;'>{h.name}</div>"
        + (f"<div style='color:#9ca3af;font-size:0.85rem;'>{h.abbreviation}</div>" if h.abbreviation else "")
        + "</div>",
        unsafe_allow_html=True,
    )
with col_m:
    st.markdown(
        f"<div style='text-align:center;font-size:3rem;font-weight:800;'>{h.score} - {a.score}</div>",
        unsafe_allow_html=True,
    )
    if detail.attendance:
        st.markdown(
            f"<div style='text-align:center;color:#9ca3af;font-size:0.85rem;'>👥 {_('attendance')}: {detail.attendance:,}</div>",
            unsafe_allow_html=True,
        )
with col_r:
    st.markdown(
        "<div style='text-align:left;'>"
        + (f"<img src='{a.logo}' width='80'>" if a.logo else "")
        + f"<div style='font-weight:700;'>{a.name}</div>"
        + (f"<div style='color:#9ca3af;font-size:0.85rem;'>{a.abbreviation}</div>" if a.abbreviation else "")
        + "</div>",
        unsafe_allow_html=True,
    )

st.divider()

if detail.headline:
    st.markdown(f"### 📰 {_('match_recap')}")
    st.info(detail.headline)
    if detail.recap:
        st.markdown(detail.recap)

if detail.events:
    st.markdown(f"### ⏱️ {_('match_timeline')}")
    for ev in detail.events:
        icon = {"goal": "⚽", "yellow_card": "🟨", "red_card": "🟥"}.get(ev.type, "🔵")
        flag = _flag_of(ev.team_abbr, h, a)
        minute_str = f"**{ev.minute}'**"
        player_str = ev.player_name if ev.player_name else ""
        st.markdown(f"<div style='text-align:center;'>{icon} {flag} {minute_str} {player_str}</div>", unsafe_allow_html=True)

st.divider()

st.markdown(f"### 📊 {_('team_stats')}")

base_keys = [
    ("possession", _("possession"), "possession", "{:.1f}%"),
    ("total_shots", _("total_shots"), "total_shots", "{}"),
    ("shots_on_target", _("shots_on_target"), "shots_on_target", "{}"),
    ("fouls", _("fouls"), "fouls", "{}"),
    ("yellow_cards", _("yellow_cards"), "yellow_cards", "{}"),
    ("red_cards", _("red_cards"), "red_cards", "{}"),
    ("corners", _("corners"), "corners", "{}"),
    ("total_passes", _("passes"), "total_passes", "{}"),
    ("accurate_passes", _("accurate_passes"), "accurate_passes", "{}"),
    ("offsides", _("offsides"), "offsides", "{}"),
    ("saves", _("saves"), "saves", "{}"),
]

stat_rows = []
for attr, label, _src, fmt in base_keys:
    hv = getattr(h, attr, None)
    av = getattr(a, attr, None)
    if hv is None and av is None:
        continue
    hv_str = fmt.format(hv) if hv is not None else "-"
    av_str = fmt.format(av) if av is not None else "-"
    stat_rows.append((label, hv_str, av_str))

if stat_rows:
    html_rows = ""
    for label, hv, av in stat_rows:
        html_rows += f"<tr><td style='padding:0.4rem 0.8rem;color:#6b7280;'>{label}</td><td style='padding:0.4rem 0.8rem;text-align:center;font-weight:600;'>{hv}</td><td style='padding:0.4rem 0.8rem;text-align:center;font-weight:600;'>{av}</td></tr>"

    h_label = h.abbreviation or h.name
    a_label = a.abbreviation or a.name
    st.markdown(
        f"""<div style='overflow-x:auto;'>
        <table style='width:100%;border-collapse:collapse;'>
        <thead><tr style='border-bottom:2px solid #e5e7eb;'>
        <th style='padding:0.5rem 0.8rem;text-align:left;color:#374151;'>{_('stat_label')}</th>
        <th style='padding:0.5rem 0.8rem;text-align:center;color:{'#1f2937'};font-weight:700;'>{h_label}</th>
        <th style='padding:0.5rem 0.8rem;text-align:center;color:{'#1f2937'};font-weight:700;'>{a_label}</th>
        </tr></thead>
        <tbody>{html_rows}</tbody>
        </table></div>""",
        unsafe_allow_html=True,
    )

st.divider()

if detail.home_lineup or detail.away_lineup:
    st.markdown(f"### 🧑‍🤝‍🧑 {_('match_lineups')}")
    home_subs = sum(1 for p in detail.home_lineup if not p.starter)
    away_subs = sum(1 for p in detail.away_lineup if not p.starter)
    total_subs = home_subs + away_subs
    show_subs = st.toggle(f"{_('show_subs')}（{total_subs}）" if is_cn else f"{_('show_subs')} ({total_subs})", value=False)
    lcol1, lcol2 = st.columns(2)
    with lcol1:
        st.markdown(f"**{h.name}**")
        if detail.home_formation:
            st.caption(f"{_('formation')}{detail.home_formation}")
        for p in detail.home_lineup:
            if show_subs or p.starter:
                badge = "🟢" if p.starter else "🔄"
                st.markdown(f"{badge} #{p.jersey} **{p.name}**  *{p.position}*")
    with lcol2:
        st.markdown(f"**{a.name}**")
        if detail.away_formation:
            st.caption(f"{_('formation')}{detail.away_formation}")
        for p in detail.away_lineup:
            if show_subs or p.starter:
                badge = "🟢" if p.starter else "🔄"
                st.markdown(f"{badge} #{p.jersey} **{p.name}**  *{p.position}*")

# -----------------------------------------------------------------------
# AI Roast section
# -----------------------------------------------------------------------

CARD_CONFIG = [
    ("roast",         "\U0001f525", "#e53e3e",  True,  "str"),
    ("winnerRoast",   "\U0001f3c6", "#dd6b20",  False, "str"),
    ("loserRoast",    "\U0001f480", "#3182ce",  False, "str"),
    ("mvp",           "\u2b50",     "#d69e2e",  False, "obj"),
    ("flop",          "\U0001f4a9", "#805ad5",  False, "obj"),
    ("turningPoint",  "\U0001f511", "#38a169",  False, "str"),
    ("tactics",       "\U0001f9e0", "#5a67d8",  False, "str"),
    ("referee",       "\U0001f3c1", "#e53e3e",  False, "str"),
    ("keyStats",      "\U0001f4ca", "#00a3c4",  False, "str"),
    ("winnerAdvice",  "\U0001f4c8", "#319795",  False, "str"),
    ("loserAdvice",   "\U0001f4c9", "#d53f8c",  False, "str"),
    ("prediction",    "\U0001f52e", "#6b46c1",  False, "str"),
    ("pickupLines",   "\U0001f4ac", "#d53f8c",  False, "arr"),
    ("whatIf",        "\U0001f914", "#f6ad55",  False, "str"),
    ("lifeLesson",    "\U0001f4a1", "#319795",  False, "str"),
]


def _md(t):
    import re
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    t = re.sub(r"\n", "<br>", t)
    return t


def _fmt_content(fmt, val):
    if fmt == "str":
        return _md(str(val))
    if fmt == "arr":
        items = val if isinstance(val, list) else []
        return "<ul style='list-style:none;padding:0;margin:0;'>" + \
               "".join(f"<li style='margin-bottom:0.4rem;'>{_md(str(i))}</li>" for i in items) + "</ul>"
    if fmt == "obj":
        items = val if isinstance(val, list) else ([val] if isinstance(val, dict) else [])
        return "<ul style='list-style:none;padding:0;margin:0;'>" + \
               "".join(
                   f"<li style='margin-bottom:0.6rem;'><strong>{_md(str(i.get('title','')))}:</strong> {_md(str(i.get('subtitle','')))}</li>"
                   for i in items
               ) + "</ul>"
    return str(val)


def _build_report_html(result: dict, h, a, detail, venue_label, lang: str = "zh") -> str:
    nav_home = _("nav_home")
    nav_analysis = _("nav_analysis")
    footer = "Powered by World Cup 2026 Roast | fwc2026.streamlit.app"

    score = f"{h.score} - {a.score}"
    home_logo = f'<img src="{h.logo}" style="height:48px;width:auto;" onerror="this.style.display=\'none\'">' if h.logo else ""
    away_logo = f'<img src="{a.logo}" style="height:48px;width:auto;" onerror="this.style.display=\'none\'">' if a.logo else ""

    title = result.get("roast", "")
    title_short = result.get("title", "")
    title_html = f'<div style="text-align:center;font-size:1.6rem;font-weight:800;margin-bottom:1rem;color:#e53e3e;">{title_short}</div>' if title_short else ""

    timeline_html = ""
    if detail.events:
        ev_items = "".join(
            '<div style="display:flex;align-items:center;justify-content:center;gap:0.5rem;padding:0.15rem 0;font-size:0.9rem;">'
            + ('<span>⚽</span>' if e.type == "goal" else '<span>🟨</span>' if e.type == "yellow_card" else '<span>🟥</span>')
            + f'<span>{_flag_of(e.team_abbr, h, a)}</span>'
            + f'<span style="font-weight:600;min-width:2.5rem;">{e.minute}\'</span>'
            + f'<span>{e.player_name}</span>'
            + '</div>'
            for e in detail.events
        )
        timeline_html = f'<div style="margin:0.8rem 0;padding:0.6rem 0.8rem;background:#f3f4f6;border-radius:10px;text-align:center;"><div style="font-size:0.8rem;font-weight:700;color:#9ca3af;text-transform:uppercase;margin-bottom:0.3rem;">{_("match_timeline")}</div>{ev_items}</div>'

    stat_keys = [
        ("possession", _("possession"), "{:.0f}%"),
        ("shots_on_target", _("shots_on_target"), "{}"),
        ("fouls", _("fouls"), "{}"),
        ("yellow_cards", _("yellow_cards"), "{}"),
        ("red_cards", _("red_cards"), "{}"),
        ("corners", _("corners"), "{}"),
    ]
    stats_html = ""
    stat_rows = ""
    for attr, label, fmt in stat_keys:
        hv = getattr(h, attr, None)
        av = getattr(a, attr, None)
        if hv is None and av is None:
            continue
        hv_s = fmt.format(hv) if hv is not None else "-"
        av_s = fmt.format(av) if av is not None else "-"
        stat_rows += f'<tr><td style="padding:0.2rem 0.5rem;color:#6b7280;font-size:0.85rem;">{label}</td><td style="padding:0.2rem 0.5rem;text-align:center;font-weight:600;font-size:0.85rem;">{hv_s}</td><td style="padding:0.2rem 0.5rem;text-align:center;font-weight:600;font-size:0.85rem;">{av_s}</td></tr>'
    if stat_rows:
        h_abbr = h.abbreviation or h.name
        a_abbr = a.abbreviation or a.name
        stats_html = f'<div style="margin:0.8rem 0;overflow-x:auto;"><table style="width:100%;border-collapse:collapse;font-size:0.85rem;"><thead><tr style="border-bottom:1px solid #e5e7eb;"><th style="padding:0.3rem 0.5rem;text-align:left;color:#374151;">{_("stat_label")}</th><th style="padding:0.3rem 0.5rem;text-align:center;color:#1f2937;font-weight:700;">{h_abbr}</th><th style="padding:0.3rem 0.5rem;text-align:center;color:#1f2937;font-weight:700;">{a_abbr}</th></tr></thead><tbody>{stat_rows}</tbody></table></div>'

    section1 = f"""
    <div id="report-1" style="padding:20px;">
        {title_html}
        <div style="display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:1rem;margin-bottom:0.5rem;">
            <div style="text-align:right;">
                {home_logo}
                <div style="font-size:1rem;font-weight:700;margin-top:0.3rem;">{h.name}</div>
            </div>
            <div style="font-size:3rem;font-weight:800;color:#e53e3e;">{score}</div>
            <div style="text-align:left;">
                {away_logo}
                <div style="font-size:1rem;font-weight:700;margin-top:0.3rem;">{a.name}</div>
            </div>
        </div>
        <div style="text-align:center;color:#9ca3af;font-size:0.9rem;margin-bottom:0.5rem;">{detail.stage} · {venue_label} · {detail.date_str}</div>
        <div style="max-width:900px;margin:0 auto;">
        {timeline_html}
        {stats_html}
        </div>
        <div class="report-footer">{footer}</div>
    </div>"""

    card_groups = [CARD_CONFIG[:3], CARD_CONFIG[3:9], CARD_CONFIG[9:]]
    sections_html = []
    sec_ids = ["report-2", "report-3", "report-4"]
    for gi, group in enumerate(card_groups):
        cards_html = ""
        for key, emoji, color, wide, fmt in group:
            val = result.get(key)
            if not val:
                continue
            border_c = color + "44"
            col_span = "grid-column: 1 / -1;" if wide else ""
            content = _fmt_content(fmt, val)
            if key == "winnerRoast":
                card_fmt = h.name if h.score > a.score else a.name
            elif key == "loserRoast":
                card_fmt = a.name if h.score > a.score else h.name
            elif key == "winnerAdvice":
                card_fmt = _("card_winnerAdvice") + " - " + (h.name if h.score > a.score else a.name)
            elif key == "loserAdvice":
                card_fmt = _("card_loserAdvice") + " - " + (a.name if h.score > a.score else h.name)
            else:
                card_fmt = _("card_" + key)
            cards_html += (
                '<div class="card" style="border:1px solid ' + border_c
                + ';border-radius:16px;padding:1.2rem 1.5rem;background:' + color
                + '08;' + col_span + '">'
                '<div class="card-header">'
                '<span class="card-emoji">' + emoji + '</span>'
                '<span class="card-label" style="color:' + color + ';">' + card_fmt + '</span>'
                '</div>'
                '<div class="card-divider"></div>'
                '<div class="card-body">' + content + '</div>'
                '</div>'
            )
        sec_id = sec_ids[gi]
        sections_html.append(f"""
    <div id="{sec_id}" style="padding:20px;">
        <div class="card-grid">{cards_html}</div>
        <div class="report-footer">{footer}</div>
    </div>""")

    buttons = f"""
    <div class="toolbar">
        <button class="btn-download" onclick="capture('report-1','match_summary')">{_("btn_section1")}</button>
        <button class="btn-download" onclick="capture('report-2','match_analysis_a')">{_("btn_section2")}</button>
        <button class="btn-download" onclick="capture('report-3','match_analysis_b')">{_("btn_section3")}</button>
        <button class="btn-download" onclick="capture('report-4','match_analysis_c')">{_("btn_section4")}</button>
        <button class="btn-download btn-all" onclick="downloadAll()">{_("btn_download_all")}</button>
    </div>"""

    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; background:#fafafa; }}
.card-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(380px,1fr)); gap:1.5rem; max-width:900px; margin:0 auto; }}
.card {{ }}
.card-header {{ display:flex; align-items:center; gap:0.5rem; margin-bottom:0.6rem; }}
.card-emoji {{ font-size:1.3rem; }}
.card-label {{ font-weight:600; font-size:1rem; }}
.card-divider {{ border-bottom:1px solid #e5e7eb; margin-bottom:0.8rem; }}
.card-body {{ color:#374151; font-size:0.95rem; line-height:1.7; }}
.card-body ul {{ list-style:none; padding:0; margin:0; }}
.card-body li {{ margin-bottom:0.4rem; }}
.card-body strong {{ font-weight:600; }}
.report-footer {{ text-align:center; margin-top:2rem; padding-top:1rem; border-top:1px solid #e5e7eb; color:#9ca3af; font-size:0.85rem; }}
.toolbar {{ text-align:center; padding:20px; display:flex; flex-wrap:wrap; justify-content:center; gap:0.5rem; }}
.btn-download {{ background:#dc2626; color:#fff; border:none; border-radius:8px; padding:0.6rem 1.2rem; font-size:0.9rem; font-weight:600; cursor:pointer; }}
.btn-download:hover {{ background:#ef4444; }}
.btn-all {{ background:#1f2937; }}
.btn-all:hover {{ background:#374151; }}
</style>
</head>
<body>
{section1}
{sections_html[0]}
{sections_html[1]}
{sections_html[2]}
{buttons}
<script src="https://cdn.jsdelivr.net/npm/html2canvas@1.4.1/dist/html2canvas.min.js"></script>
<script>
var matchTitle = '{h.name.replace("'", "\\'")} vs {a.name.replace("'", "\\'")}';
var dlQueue = [];
function dlAdd(fn) {{ dlQueue.push(fn); if (dlQueue.length===1) dlNext(); }}
function dlNext() {{
    if (!dlQueue.length) return;
    dlQueue[0](function() {{ dlQueue.shift(); setTimeout(dlNext, 800); }});
}}
function capture(id, idx) {{
    dlAdd(function(done) {{
        html2canvas(document.getElementById(id), {{ scale:2, useCORS:true }})
            .then(function(canvas) {{
                var link = document.createElement('a');
                link.download = matchTitle.replace(/[^a-zA-Z0-9\\u4e00-\\u9fff]/g,'_') + '_' + idx + '.png';
                link.href = canvas.toDataURL('image/png');
                link.click();
                done();
            }})
            .catch(function(err) {{
                document.getElementById('err').textContent = '\\u622a\\u56fe\\u5931\\u8d25: ' + err.message;
                done();
            }});
    }});
}}
function downloadAll() {{
    capture('report-4', 'analysis_c');
    capture('report-3', 'analysis_b');
    capture('report-2', 'analysis_a');
    capture('report-1', 'summary');
}}
</script>
<p id="err" style="color:red;text-align:center;padding:0 20px 20px;"></p>
</body>
</html>"""


def _on_analyze():
    from lib.ai import analyze_match

    status = st.status(_("spinner_ai"), expanded=True)
    try:
        r = analyze_match(detail, lang=st.session_state.get("lang", "zh"))
        status.update(label="✅ 分析完成", state="complete")
        st.session_state.analysis_result = r
        st.rerun()
    except Exception as e:
        status.update(label="❌ 分析失败", state="error")
        st.error(f"{_('ai_error')}: {e}")


st.divider()
st.markdown(f"### {_('ai_section_title')}")

result = st.session_state.get("analysis_result")
if result:
    report_html = _build_report_html(result, h, a, detail, venue_label, lang=st.session_state.get("lang", "zh"))
    st.components.v1.html(report_html, height=1800, scrolling=True)
    st.divider()
    if st.button(_("btn_rerun_ai"), use_container_width=True):
        st.session_state.analysis_result = None
        st.rerun()
else:
    st.info(_("ai_hint"))
    if st.button(_("btn_run_ai"), type="primary", use_container_width=True):
        _on_analyze()

st.divider()
st.page_link("streamlit_app.py", label=_("goto_home"), use_container_width=True)
