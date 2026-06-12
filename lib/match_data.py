import httpx
from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Optional

BASE_URL = "https://site.api.espn.com/apis/site/v2/sports/soccer/fifa.world"
TOURNAMENT_START = date(2026, 6, 11)

_http = httpx.Client(timeout=15)

TEAM_NAMES_CN = {
    "Argentina": "阿根廷", "Australia": "澳大利亚", "Austria": "奥地利",
    "Belgium": "比利时", "Brazil": "巴西",
    "Bosnia and Herzegovina": "波黑", "Bosnia-Herzegovina": "波黑",
    "Cabo Verde": "佛得角", "Canada": "加拿大", "Colombia": "哥伦比亚",
    "Congo DR": "刚果（金）", "DR Congo": "刚果（金）",
    "Croatia": "克罗地亚", "Curaçao": "库拉索", "Côte d'Ivoire": "科特迪瓦",
    "Czechia": "捷克",
    "Denmark": "丹麦", "Ecuador": "厄瓜多尔", "Egypt": "埃及",
    "England": "英格兰", "France": "法国",
    "Germany": "德国", "Ghana": "加纳",
    "Haiti": "海地",
    "IR Iran": "伊朗", "Iran": "伊朗", "Iraq": "伊拉克",
    "Ivory Coast": "科特迪瓦",
    "Japan": "日本", "Jordan": "约旦",
    "Korea Republic": "韩国", "South Korea": "韩国",
    "Mexico": "墨西哥", "Morocco": "摩洛哥",
    "Netherlands": "荷兰", "New Zealand": "新西兰", "Nigeria": "尼日利亚",
    "Norway": "挪威",
    "Panama": "巴拿马", "Paraguay": "巴拉圭", "Poland": "波兰",
    "Portugal": "葡萄牙",
    "Qatar": "卡塔尔",
    "Saudi Arabia": "沙特阿拉伯", "Scotland": "苏格兰",
    "Senegal": "塞内加尔", "Serbia": "塞尔维亚",
    "South Africa": "南非", "Spain": "西班牙", "Sweden": "瑞典",
    "Switzerland": "瑞士",
    "Tunisia": "突尼斯", "Turkey": "土耳其", "Türkiye": "土耳其",
    "Ukraine": "乌克兰",
    "United States": "美国", "USA": "美国", "Uruguay": "乌拉圭",
    "Uzbekistan": "乌兹别克斯坦",
    "Wales": "威尔士",
}

POSITIONS_CN = {
    "Goalkeeper": "门将", "Defender": "后卫", "Midfielder": "中场",
    "Forward": "前锋", "Striker": "前锋",
    "Center Defender": "中后卫", "Center Back": "中后卫",
    "Center Left Defender": "左中卫", "Center Right Defender": "右中卫",
    "Left Back": "左后卫", "Right Back": "右后卫",
    "Left Midfielder": "左中场", "Right Midfielder": "右中场",
    "Center Left Midfielder": "左中场", "Center Right Midfielder": "右中场",
    "Defensive Midfielder": "防守中场", "Attacking Midfielder": "进攻中场",
    "Central Midfielder": "中场", "Center Midfielder": "中前卫",
    "Left Wing": "左边锋", "Right Wing": "右边锋",
    "Left Forward": "左边锋", "Right Forward": "右边锋",
    "Center Forward": "中锋", "Second Striker": "二前锋",
    "Winger": "边锋",
}

VENUE_NAMES_CN = {
    # Mexico (3)
    "Estadio Azteca": "阿兹特克体育场",
    "Estadio Akron": "阿克伦体育场",
    "Estadio Banorte": "BBVA体育场",
    "Estadio BBVA": "BBVA体育场",
    "Estadio Guadalajara": "阿克伦体育场",
    "Estadio Monterrey": "BBVA体育场",
    # Canada (2)
    "BMO Field": "BMO球场",
    "BC Place": "BC体育馆",
    # USA (11)
    "SoFi Stadium": "SoFi体育场",
    "MetLife Stadium": "大都会人寿体育场",
    "AT&T Stadium": "AT&T体育场",
    "Mercedes-Benz Stadium": "梅赛德斯-奔驰体育场",
    "Hard Rock Stadium": "硬石体育场",
    "NRG Stadium": "NRG体育场",
    "Gillette Stadium": "吉列体育场",
    "Lincoln Financial Field": "林肯金融球场",
    "Lumen Field": "流明球场",
    "Lumen Field Seattle": "流明球场",
    "GEHA Field at Arrowhead Stadium": "箭头体育场",
    "Arrowhead Stadium": "箭头体育场",
    "Levi's Stadium": "李维斯体育场",
    "Levis Stadium": "李维斯体育场",
    # Generic FIFA names
    "Mexico City Stadium": "墨西哥城体育场",
    "Toronto Stadium": "多伦多体育场",
    "Boston Stadium": "波士顿体育场",
    "Dallas Stadium": "达拉斯体育场",
    "Houston Stadium": "休斯敦体育场",
    "Kansas City Stadium": "堪萨斯城体育场",
    "Los Angeles Stadium": "洛杉矶体育场",
    "Miami Stadium": "迈阿密体育场",
    "New York New Jersey Stadium": "纽约新泽西体育场",
    "Philadelphia Stadium": "费城体育场",
    "San Francisco Bay Area Stadium": "旧金山湾区体育场",
    "Seattle Stadium": "西雅图体育场",
}

@dataclass
class MatchSummary:
    event_id: str
    home_team: str
    home_abbr: str
    home_logo: str
    home_score: int
    away_team: str
    away_abbr: str
    away_logo: str
    away_score: int
    venue: str
    date_str: str
    stage: str
    is_completed: bool
    is_live: bool
    attendance: int


@dataclass
class TeamStats:
    name: str
    abbreviation: str
    logo: str
    score: int
    possession: Optional[float] = None
    total_shots: Optional[int] = None
    shots_on_target: Optional[int] = None
    fouls: Optional[int] = None
    yellow_cards: Optional[int] = None
    red_cards: Optional[int] = None
    corners: Optional[int] = None
    total_passes: Optional[int] = None
    accurate_passes: Optional[int] = None
    offsides: Optional[int] = None
    saves: Optional[int] = None


@dataclass
class MatchEvent:
    type: str
    minute: int
    team_id: str
    team_abbr: str
    player_name: str
    score_value: int = 0


@dataclass
class PlayerInfo:
    name: str
    jersey: str
    position: str
    starter: bool


@dataclass
class MatchDetail:
    event_id: str
    home: TeamStats
    away: TeamStats
    venue: str
    date_str: str
    stage: str
    attendance: int
    headline: str
    recap: str
    events: list[MatchEvent] = field(default_factory=list)
    home_formation: str = ""
    away_formation: str = ""
    home_lineup: list[PlayerInfo] = field(default_factory=list)
    away_lineup: list[PlayerInfo] = field(default_factory=list)


def _parse_scoreboard_date(raw: dict, dt: date) -> list[MatchSummary]:
    """Parse ESPN scoreboard response into MatchSummary list."""
    matches = []
    for event in raw.get("events", []):
        comps = event.get("competitions", [])
        if not comps:
            continue
        comp = comps[0]

        competitors = comp.get("competitors", [])
        if len(competitors) < 2:
            continue

        home_raw = next((c for c in competitors if c.get("homeAway") == "home"), competitors[0])
        away_raw = next((c for c in competitors if c.get("homeAway") == "away"), competitors[1])

        status = comp.get("status", {}).get("type", {})
        completed = status.get("completed", False)
        state = status.get("state", "")
        is_live = state == "in"

        home_team = home_raw.get("team", {})
        away_team = away_raw.get("team", {})

        try:
            home_score = int(home_raw.get("score", "0"))
        except (ValueError, TypeError):
            home_score = 0
        try:
            away_score = int(away_raw.get("score", "0"))
        except (ValueError, TypeError):
            away_score = 0

        try:
            attendance = int(comp.get("attendance", 0))
        except (ValueError, TypeError):
            attendance = 0

        venue_info = comp.get("venue", {})
        venue = venue_info.get("fullName") or venue_info.get("displayName") or ""

        stage = event.get("season", {}).get("slug", "").replace("-", " ").title()

        matches.append(MatchSummary(
            event_id=str(event.get("id", "")),
            home_team=home_team.get("displayName", ""),
            home_abbr=home_team.get("abbreviation", ""),
            home_logo=home_team.get("logo", ""),
            home_score=home_score,
            away_team=away_team.get("displayName", ""),
            away_abbr=away_team.get("abbreviation", ""),
            away_logo=away_team.get("logo", ""),
            away_score=away_score,
            venue=venue,
            date_str=dt.strftime("%Y-%m-%d"),
            stage=stage,
            is_completed=completed,
            is_live=is_live,
            attendance=attendance,
        ))
    return matches


def _find_stat(stats: list[dict], name: str) -> Optional[str]:
    for s in stats:
        if s.get("name") == name:
            return s.get("displayValue")
    return None


def _parse_int(val) -> Optional[int]:
    if val is None:
        return None
    try:
        return int(float(val))
    except (ValueError, TypeError):
        return None


def _parse_float(val) -> Optional[float]:
    if val is None:
        return None
    try:
        return float(val)
    except (ValueError, TypeError):
        return None


def _extract_player_name(d: dict) -> str:
    """Get player name from athletesInvolved (scoreboard) or participants (summary)."""
    athletes = d.get("athletesInvolved", [])
    if athletes:
        return athletes[0].get("displayName", "")
    participants = d.get("participants", [])
    if participants:
        return participants[0].get("athlete", {}).get("displayName", "")
    return ""


def _parse_minute(display_value: str) -> int:
    """Parse clock display like '9', "90'+2'", "45'+5'" into base minute."""
    s = str(display_value).replace("'", "")
    idx = s.find("+")
    if idx >= 0:
        s = s[:idx]
    return _parse_int(s) or 0


def _extract_events(details: list[dict], team_id_map: dict) -> list[MatchEvent]:
    events = []
    for d in details:
        clock = d.get("clock", {})
        minute = _parse_minute(clock.get("displayValue", "0"))
        team = d.get("team", {})
        team_id = str(team.get("id", ""))
        team_abbr = team_id_map.get(team_id, "")

        player_name = _extract_player_name(d)

        if d.get("scoringPlay"):
            events.append(MatchEvent("goal", minute, team_id, team_abbr, player_name, 1))
        if d.get("yellowCard"):
            events.append(MatchEvent("yellow_card", minute, team_id, team_abbr, player_name))
        if d.get("redCard"):
            events.append(MatchEvent("red_card", minute, team_id, team_abbr, player_name))

    events.sort(key=lambda e: e.minute)
    return events


def fetch_matches_by_date(dt: date) -> list[MatchSummary]:
    """Fetch matches for a single date."""
    url = f"{BASE_URL}/scoreboard?dates={dt.strftime('%Y%m%d')}"
    try:
        resp = _http.get(url)
        resp.raise_for_status()
        raw = resp.json()
        return _parse_scoreboard_date(raw, dt)
    except Exception:
        return []


def fetch_all_matches() -> list[MatchSummary]:
    """Fetch all matches from tournament start to today."""
    today = date.today()
    all_matches = []
    current = TOURNAMENT_START
    while current <= today:
        all_matches.extend(fetch_matches_by_date(current))
        current += timedelta(days=1)
    return all_matches


def _extract_boxscore_teams(boxscore: dict, header_scores: dict[str, int]) -> tuple[TeamStats, TeamStats]:
    """Extract team stats from boxscore.teams (has the 28-stats array)."""
    teams = boxscore.get("teams", [])
    result = []
    for entry in teams:
        t = entry.get("team", {})
        tid = str(t.get("id", ""))
        stats = entry.get("statistics", [])
        score = header_scores.get(tid, 0)
        result.append((tid, TeamStats(
            name=t.get("displayName", ""),
            abbreviation=t.get("abbreviation", ""),
            logo=t.get("logo", ""),
            score=score,
            possession=_parse_float(_find_stat(stats, "possessionPct")),
            total_shots=_parse_int(_find_stat(stats, "totalShots")),
            shots_on_target=_parse_int(_find_stat(stats, "shotsOnTarget")),
            fouls=_parse_int(_find_stat(stats, "foulsCommitted")),
            yellow_cards=_parse_int(_find_stat(stats, "yellowCards")),
            red_cards=_parse_int(_find_stat(stats, "redCards")),
            corners=_parse_int(_find_stat(stats, "wonCorners")),
            total_passes=_parse_int(_find_stat(stats, "totalPasses")),
            accurate_passes=_parse_int(_find_stat(stats, "accuratePasses")),
            offsides=_parse_int(_find_stat(stats, "offsides")),
            saves=_parse_int(_find_stat(stats, "saves")),
        )))

    if len(result) >= 2:
        return result[0][1], result[1][1]
    return result[0][1], result[0][1]


def fetch_match_detail(event_id: str) -> Optional[MatchDetail]:
    """Fetch full match detail including stats, lineup, events."""
    url = f"{BASE_URL}/summary?event={event_id}"
    try:
        resp = _http.get(url)
        resp.raise_for_status()
        raw = resp.json()
    except Exception:
        return None

    header = raw.get("header", {})
    comps = header.get("competitions", [])
    if not comps:
        return None
    comp = comps[0]

    competitors = comp.get("competitors", [])

    status = comp.get("status", {}).get("type", {})
    stage = status.get("description", "Group Stage")

    venue_info = comp.get("venue", {})
    venue = venue_info.get("fullName") or venue_info.get("displayName") or ""

    try:
        attendance = int(comp.get("attendance", 0))
    except (ValueError, TypeError):
        attendance = 0

    date_str = comp.get("date", "")[:10]

    team_id_map = {}
    header_scores = {}
    for c in competitors:
        t = c.get("team", {})
        tid = str(t.get("id", ""))
        team_id_map[tid] = t.get("abbreviation", "")
        try:
            header_scores[tid] = int(c.get("score", "0"))
        except (ValueError, TypeError):
            header_scores[tid] = 0

    boxscore = raw.get("boxscore", {})
    home_stats, away_stats = _extract_boxscore_teams(boxscore, header_scores)

    details = comp.get("details", [])
    events = _extract_events(details, team_id_map)

    article = raw.get("article", {})
    headline = article.get("headline", "") if article else ""
    recap = article.get("description", "") if article else ""

    home_formation = ""
    away_formation = ""
    home_lineup = []
    away_lineup = []

    rosters = raw.get("rosters", [])
    for roster in rosters:
        team_id = str(roster.get("team", {}).get("id", ""))
        formation = roster.get("formation", "")
        players = []
        for p in roster.get("roster", []):
            athlete = p.get("athlete", {})
            players.append(PlayerInfo(
                name=athlete.get("displayName", ""),
                jersey=str(p.get("jersey", "")),
                position=p.get("position", {}).get("name", ""),
                starter=p.get("starter", False),
            ))

        abbr = team_id_map.get(team_id, "")
        if abbr == home_stats.abbreviation:
            home_formation = formation
            home_lineup = players
        else:
            away_formation = formation
            away_lineup = players

    return MatchDetail(
        event_id=event_id,
        home=home_stats,
        away=away_stats,
        venue=venue,
        date_str=date_str,
        stage=stage,
        attendance=attendance,
        headline=headline,
        recap=recap,
        events=events,
        home_formation=home_formation,
        away_formation=away_formation,
        home_lineup=home_lineup,
        away_lineup=away_lineup,
    )


# ---------------------------------------------------------------------------
# CCTV (Chinese) data pipeline — independent from ESPN
# ---------------------------------------------------------------------------

CCTV_BASE = "https://cbs-u.sports.cctv.com"
_CCTV_ID_CACHE: Optional[dict[str, int]] = None


def _cctv_get(path: str, timeout: int = 15) -> Optional[dict]:
    try:
        with httpx.Client(timeout=timeout, follow_redirects=True) as c:
            resp = c.get(f"{CCTV_BASE}{path}")
            resp.raise_for_status()
            resp.encoding = "utf-8"
            return resp.json()
    except Exception:
        return None


def _fetch_cctv_schedule() -> list[dict]:
    """Fetch all World Cup matches from CCTV season_game_list API."""
    try:
        with httpx.Client(timeout=15, follow_redirects=True) as c:
            resp = c.get(
                f"{CCTV_BASE}/pc/game/season_game_list",
                params={"leagueId": 3400, "season": 2026, "client": "pc"},
                headers={"User-Agent": "Mozilla/5.0"},
            )
            resp.raise_for_status()
            data = resp.json()
            if data.get("code") == 88888 and data.get("results"):
                return data["results"]
    except Exception:
        return []
    return []


def _build_cctv_id_map(matches: list[MatchSummary]) -> dict[str, int]:
    """Build ESPN event_id → CCTV game_id mapping via team name matching."""
    cctv_matches = _fetch_cctv_schedule()
    id_map: dict[str, int] = {}
    for cm in cctv_matches:
        home_cn = cm.get("homeName", "")
        away_cn = cm.get("guestName", "")
        for m in matches:
            mh = TEAM_NAMES_CN.get(m.home_team, "")
            ma = TEAM_NAMES_CN.get(m.away_team, "")
            if home_cn == mh and away_cn == ma:
                id_map[m.event_id] = cm["id"]
                break
    return id_map


def _build_cctv_detail(cctv_id: int, event_id: str) -> Optional[MatchDetail]:
    """Build MatchDetail entirely from CCTV API data."""
    gd = _cctv_get(f"/pc/game/game_detail?id={cctv_id}&copyright=1")
    if not gd or gd.get("errorcode") != 200:
        return None

    home_cn = gd.get("homeName", "")
    away_cn = gd.get("guestName", "")
    home_logo = gd.get("homePicUrl", "")
    away_logo = gd.get("guestPicUrl", "")
    home_score = gd.get("homeScore", 0) or 0
    away_score = gd.get("guestScore", 0) or 0
    venue = gd.get("gamePlace", "")
    date_str = gd.get("startTime", "")[:10]
    round_desc = gd.get("gameRound", "")
    group_desc = gd.get("roundType", "")
    stage = f"{round_desc} {group_desc}" if group_desc else (round_desc or "世界杯")

    # team_stats
    ts = _cctv_get(f"/statistics/football/game/team_stats?gameId={cctv_id}")
    ts_h: dict = {}
    ts_a: dict = {}
    if ts and ts.get("success") and ts.get("results") and len(ts["results"]) == 2:
        ts_h, ts_a = ts["results"][0], ts["results"][1]

    home_stats = TeamStats(
        name=home_cn, abbreviation="", logo=home_logo, score=home_score,
        possession=float(ts_h.get("possessions", 0)),
        total_shots=ts_h.get("shots"), shots_on_target=ts_h.get("shotsOnGoal"),
        fouls=ts_h.get("fouls"), yellow_cards=ts_h.get("yellowCards"),
        red_cards=ts_h.get("redCards"), corners=ts_h.get("cornerKicks"),
        offsides=ts_h.get("offsides"),
    )
    away_stats = TeamStats(
        name=away_cn, abbreviation="", logo=away_logo, score=away_score,
        possession=float(ts_a.get("possessions", 0)),
        total_shots=ts_a.get("shots"), shots_on_target=ts_a.get("shotsOnGoal"),
        fouls=ts_a.get("fouls"), yellow_cards=ts_a.get("yellowCards"),
        red_cards=ts_a.get("redCards"), corners=ts_a.get("cornerKicks"),
        offsides=ts_a.get("offsides"),
    )

    # player_stats (lineup)
    home_formation = ""
    away_formation = ""
    home_lineup: list[PlayerInfo] = []
    away_lineup: list[PlayerInfo] = []
    ps = _cctv_get(f"/statistics/football/game/player_stats?gameId={cctv_id}")
    if ps and ps.get("success") and ps.get("data"):
        pd = ps["data"]
        home_formation = pd.get("homeFormation", "")
        away_formation = pd.get("visitingFormation", "")
        for p in pd.get("homePlayers", []):
            home_lineup.append(PlayerInfo(
                name=p.get("playerName", ""),
                jersey=str(p.get("jerseyNo", "")),
                position=p.get("position", ""),
                starter=p.get("starter", 0) == 1,
            ))
        for p in pd.get("guestPlayers", []):
            away_lineup.append(PlayerInfo(
                name=p.get("playerName", ""),
                jersey=str(p.get("jerseyNo", "")),
                position=p.get("position", ""),
                starter=p.get("starter", 0) == 1,
            ))

    # events
    events: list[MatchEvent] = []
    ev = _cctv_get(f"/statistics/football/game/event?gameId={cctv_id}")
    if ev and ev.get("success") and ev.get("results"):
        event_map = {1: "goal", 4: "yellow_card"}
        for e in ev["results"]:
            et = e.get("eventType")
            if et not in event_map:
                continue
            minute = _parse_minute(str(e.get("minutes", "0")))
            is_home = e.get("isHome", 0) == 1
            ev_type = event_map[et]
            player_name = e.get("playerName", "")
            score_val = 1 if ev_type == "goal" else 0
            events.append(MatchEvent(
                type=ev_type, minute=minute,
                team_id="home" if is_home else "away",
                team_abbr=home_cn if is_home else away_cn,
                player_name=player_name, score_value=score_val,
            ))

    events.sort(key=lambda e: e.minute)

    return MatchDetail(
        event_id=event_id,
        home=home_stats, away=away_stats,
        venue=venue, date_str=date_str, stage=stage,
        attendance=0, headline="", recap="",
        events=events,
        home_formation=home_formation, away_formation=away_formation,
        home_lineup=home_lineup, away_lineup=away_lineup,
    )


def fetch_match_detail_cn(event_id: str, matches: Optional[list[MatchSummary]] = None) -> Optional[MatchDetail]:
    """Fetch match detail from CCTV (Chinese). Falls back to ESPN + dict on failure."""
    global _CCTV_ID_CACHE
    if _CCTV_ID_CACHE is None and matches is not None:
        _CCTV_ID_CACHE = _build_cctv_id_map(matches)

    cctv_id = (_CCTV_ID_CACHE or {}).get(event_id)
    if cctv_id is not None:
        detail = _build_cctv_detail(cctv_id, event_id)
        if detail is not None:
            return detail

    detail = fetch_match_detail(event_id)
    if detail is None:
        return None
    detail.home.name = TEAM_NAMES_CN.get(detail.home.name, detail.home.name)
    detail.away.name = TEAM_NAMES_CN.get(detail.away.name, detail.away.name)
    for p in detail.home_lineup + detail.away_lineup:
        p.position = POSITIONS_CN.get(p.position, p.position)
    return detail
