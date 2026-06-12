import base64
from pathlib import Path
from datetime import date
from collections import defaultdict

import streamlit as st

_logo_path = Path(__file__).parent / "logo.svg"
if _logo_path.exists():
    _jpg_b64 = base64.b64encode(_logo_path.read_bytes()).decode()
    _icon = f"data:image/svg+xml;base64,{_jpg_b64}"
else:
    _icon = "⚽"

st.set_page_config(
    page_title="World Cup 26 照妖镜 | WC26 Roast",
    page_icon=_icon,
    layout="wide",
)

st.markdown(
    """
    <style>
    #MainMenu, .stDeployButton, [data-testid="stStatusWidget"], [data-testid="stSidebarNav"] { visibility: hidden; display: none; }
    .match-card {
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        background: #ffffff;
        margin-bottom: 0.8rem;
        transition: box-shadow 0.2s;
    }
    .match-card:hover { box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
    .match-score {
        font-size: 1.8rem;
        font-weight: 700;
        text-align: center;
        letter-spacing: 0.1em;
    }
    .match-team {
        font-size: 1rem;
        font-weight: 600;
    }
    .match-meta {
        color: #9ca3af;
        font-size: 0.85rem;
    }
    .badge-completed {
        background: #d1fae5;
        color: #065f46;
        padding: 0.15rem 0.6rem;
        border-radius: 99px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-block;
    }
    .badge-live {
        background: #fef3c7;
        color: #92400e;
        padding: 0.15rem 0.6rem;
        border-radius: 99px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-block;
    }
    .badge-scheduled {
        background: #f3f4f6;
        color: #6b7280;
        padding: 0.15rem 0.6rem;
        border-radius: 99px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-block;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

from i18n import _

_cn_team_names = None
_cn_venue_names = None


def _stage_cn(stage: str) -> str:
    key = {
        "Group Stage": "stage_group",
        "Round of 32": "stage_round_32",
        "Round of 16": "stage_round_16",
        "Quarterfinal": "stage_quarter",
        "Semifinal": "stage_semi",
        "Final": "stage_final",
        "Third Place": "stage_third",
    }.get(stage)
    return _(key) if key else stage


def _team_cn(name: str) -> str:
    global _cn_team_names
    if _cn_team_names is None:
        from lib.match_data import TEAM_NAMES_CN
        _cn_team_names = TEAM_NAMES_CN
    return _cn_team_names.get(name, name)


def _venue_cn(name: str) -> str:
    global _cn_venue_names
    if _cn_venue_names is None:
        from lib.match_data import VENUE_NAMES_CN
        _cn_venue_names = VENUE_NAMES_CN
    return _cn_venue_names.get(name, name)


@st.cache_data(ttl=300, show_spinner=False)
def get_cached_matches():
    from lib.match_data import fetch_all_matches
    return fetch_all_matches()


def _init():
    defaults = {
        "lang": "zh",
        "selected_match_id": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


_init()

from lib.sidebar import render_sidebar
render_sidebar()

title_col, title_col3 = st.columns([10, 5])
with title_col:
    logo_html = ""
    logo_path = Path(__file__).parent / "logo.svg"
    if logo_path.exists():
        b64 = base64.b64encode(logo_path.read_bytes()).decode()
        logo_html = f'<img src="data:image/svg+xml;base64,{b64}" style="width:42px;height:42px;vertical-align:middle;margin-right:10px;">'
    st.markdown(
        f"<h1 style='margin:0;display:flex;align-items:center;'>{logo_html}{_('title')}</h1>",
        unsafe_allow_html=True,
    )

with title_col3:
    lang_opts = {"简体中文": "zh", "English": "en"}
    idx = list(lang_opts.values()).index(st.session_state.lang)
    sel = st.radio(
        "Lang",
        options=list(lang_opts.keys()),
        index=idx,
        horizontal=True,
        label_visibility="collapsed",
    )
    if lang_opts[sel] != st.session_state.lang:
        st.session_state.lang = lang_opts[sel]
        st.rerun()

st.divider()

st.markdown(f"### {_('home_heading')}")
st.caption(_("home_desc"))

st.divider()

with st.spinner(_("loading_matches")):
    matches = get_cached_matches()

completed = [m for m in matches if m.is_completed]
live = [m for m in matches if m.is_live]
scheduled = [m for m in matches if not m.is_completed and not m.is_live]

if not matches:
    st.info(_("no_matches"))
    st.stop()

matches_by_date = defaultdict(list)
for m in matches:
    matches_by_date[m.date_str].append(m)

for date_str in sorted(matches_by_date.keys(), reverse=True):
    day_matches = matches_by_date[date_str]
    date_obj = date.fromisoformat(date_str)
    date_label = date_obj.strftime("%B %d, %Y" if st.session_state.lang == "en" else "%Y年%m月%d日")
    st.markdown(f"#### 📅 {date_label}")
    st.markdown(f"<div style='margin-bottom:0.5rem;color:#9ca3af;font-size:0.85rem;'>{len(day_matches)} match(es)</div>", unsafe_allow_html=True)

    for match in day_matches:
        status_badge = ""
        if match.is_completed:
            status_badge = f'<span class="badge-completed">{_("match_completed")}</span>'
        elif match.is_live:
            status_badge = f'<span class="badge-live">{_("match_live")}</span>'
        else:
            status_badge = f'<span class="badge-scheduled">{_("match_scheduled")}</span>'

        st.markdown(
            f'<div class="match-card">'
            f'<div style="display:flex;align-items:center;gap:0.8rem;">',
            unsafe_allow_html=True,
        )

        cols = st.columns([0.5, 2, 1.5, 2, 0.5, 1.5])
        with cols[0]:
            if match.home_logo:
                st.image(match.home_logo, width=36)
        with cols[1]:
            ht = _team_cn(match.home_team) if st.session_state.lang == "zh" else match.home_team
            st.markdown(
                f'<div class="match-team" style="text-align:right;">{ht}</div>',
                unsafe_allow_html=True,
            )
        with cols[2]:
            score_color = "#1f2937" if match.is_completed else "#d1d5db"
            st.markdown(
                f'<div class="match-score" style="color:{score_color};">'
                f'{match.home_score} - {match.away_score}'
                f'</div>',
                unsafe_allow_html=True,
            )
        with cols[3]:
            at = _team_cn(match.away_team) if st.session_state.lang == "zh" else match.away_team
            st.markdown(
                f'<div class="match-team">{at}</div>',
                unsafe_allow_html=True,
            )
        with cols[4]:
            if match.away_logo:
                st.image(match.away_logo, width=36)
        with cols[5]:
            if match.is_completed:
                if st.button("🔥 " + _("btn_roast"), key=f"roast_{match.event_id}"):
                    st.session_state.selected_match_id = match.event_id
                    st.switch_page("pages/1_Analysis.py")
            else:
                st.markdown(status_badge, unsafe_allow_html=True)

        st.markdown(
            f'<div style="display:flex;align-items:center;gap:0.6rem;margin-top:0.3rem;padding-left:0.2rem;">'
            f'<span class="match-meta">{_stage_cn(match.stage)}</span>'
            f'<span class="match-meta">·</span>'
            f'<span class="match-meta">{_venue_cn(match.venue) if st.session_state.lang == "zh" else match.venue}</span>'
            f'</div>',
            unsafe_allow_html=True,
        )

        st.markdown('</div>', unsafe_allow_html=True)

st.divider()
st.caption(_("footer"))
