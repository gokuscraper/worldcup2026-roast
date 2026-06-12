import json
import os
import time
import traceback
from openai import OpenAI

from lib.match_data import MatchDetail

MATCH_PROMPT = """You are the most savage, sharp, hilarious football analyst on the planet. You roast World Cup matches so accurately that even the losing team wants to repost it. Your report should be a screenshot-worthy masterpiece that people feel compelled to share.

Analyze the match data below, then output STRICT JSON with exactly these fields:

- "title": 1 short punchy line (max 7 words). A viral-worthy headline that captures the match narrative — focus on the contrast between the two teams' performance or the most meme-able storyline.
- "roast": 2-3 paragraphs. The centerpiece. Savage commentary on the match — call out bad plays, lucky goals, boring moments, defensive disasters, shaky keepers, overhyped stars who flopped. Make it sting but hilarious. This is the part people screenshot. (Markdown)
- "winnerRoast": 1-2 paragraphs. Separate roast of the winning team — what they did wrong even though they won, lucky breaks, ugly goals, flattered by the scoreline. (Markdown)
- "loserRoast": 1-2 paragraphs. Separate roast of the losing team — bottle jobs, missed chances, tactical disasters, individual howlers. (Markdown)
- "mvp": {{"title": "Player Name or Team Name", "subtitle": "Why they were the best"}}
- "flop": {{"title": "Player Name or Team Name", "subtitle": "Why they had a nightmare"}}
- "turningPoint": 1-2 paragraphs. The moment that changed the game (goal, red card, miss, save, injury, sub). (Markdown)
- "tactics": 1-2 paragraphs. Tactical take — formation battles, pressing, counter-attacks, manager's decisions. (Markdown)
- "referee": 1-2 paragraphs. Referee review — controversial calls, missed fouls, card decisions, VAR drama. (Markdown)
- "keyStats": 1-2 paragraphs. Call out 3-4 key stats that tell the real story (possession, shots on target, fouls, cards, etc.). Twist the numbers into a narrative. (Markdown)
- "winnerAdvice": 1-2 paragraphs. What the winning team needs to fix or improve going forward. (Markdown)
- "loserAdvice": 1-2 paragraphs. What the losing team needs to fix or improve going forward. (Markdown)
- "prediction": 1-2 paragraphs. What this result means for the rest of the tournament — who they face next, chances of advancing, overall outlook. (Markdown)
- "pickupLines": 3 funny/clever football-themed pickup lines inspired by this match. Array of strings.
- "whatIf": 1-2 paragraphs. Written from the perspective of a guy pretending to be a football expert showing off to his buddies — opens with hype ("Bro that match was INSANE"), throws out hot takes that sound analytical but are really just casual observations. Focus on the weirdest/most meme-able moments. (Markdown)
- "lifeLesson": 1 paragraph. What life lesson can we take away from this match? Be creative, funny, or surprisingly deep. (Markdown)

Rules:
- All string fields support Markdown (**bold**, *italic*, line breaks)
- Be specific — reference actual players, goals, minutes, stats from the data
- Keep it unique to this match, not generic football commentary
- Write in the user's language ({lang}). If Chinese → 地道中文, 充满网感, 像足球评论区神评一样有传播力; If English → natural, witty, meme-aware, like a viral Twitter thread
- Output ONLY valid JSON, no other text before or after"""


def _get_key(name: str) -> str:
    key = os.getenv(name, "")
    if not key:
        try:
            import streamlit as st
            key = st.secrets.get(name, "")
        except Exception:
            pass
    return key


def _call_api(key: str, base_url: str, model: str, lang: str, match_data: str, max_tokens: int = 4096) -> str:
    client = OpenAI(api_key=key, base_url=base_url)
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": MATCH_PROMPT.format(lang=lang)},
            {"role": "user", "content": f"## Match Data\n{match_data}"},
        ],
        temperature=0.7,
        max_tokens=max_tokens,
    )
    return resp.choices[0].message.content


def _parse_json(raw: str) -> dict:
    raw = raw.strip()
    if not raw:
        raise ValueError("AI returned empty response")
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[-1]
        raw = raw.rsplit("```", 1)[0].strip()
    if not raw:
        raise ValueError("AI returned only code fences, no JSON")
    return json.loads(raw)


def _format_match_data(detail: MatchDetail) -> str:
    h, a = detail.home, detail.away
    lines = [
        f"Match: {h.name} vs {a.name}",
        f"Score: {h.score} - {a.score}",
        f"Stage: {detail.stage}",
        f"Venue: {detail.venue}",
        f"Date: {detail.date_str}",
        "",
        "Events:",
    ]
    for ev in detail.events:
        evt = {"goal": "GOAL", "yellow_card": "YELLOW", "red_card": "RED"}.get(ev.type, ev.type)
        team = ev.team_abbr or ""
        lines.append(f"  {evt} {ev.minute}' {team} {ev.player_name}")
    lines.extend([
        "",
        "Team Stats:",
        f"  Home({h.name}): possession={h.possession:.0f}% shots={h.total_shots} shotsOnTarget={h.shots_on_target} fouls={h.fouls} yellowCards={h.yellow_cards} redCards={h.red_cards} corners={h.corners} offsides={h.offsides}",
        f"  Away({a.name}): possession={a.possession:.0f}% shots={a.total_shots} shotsOnTarget={a.shots_on_target} fouls={a.fouls} yellowCards={a.yellow_cards} redCards={a.red_cards} corners={a.corners} offsides={a.offsides}",
        "",
        "Formations & Lineups (starters only):",
        f"  {h.name} formation: {detail.home_formation}",
        f"  {a.name} formation: {detail.away_formation}",
    ])
    for label, lineup in [(h.name, detail.home_lineup), (a.name, detail.away_lineup)]:
        lines.append(f"  {label} starters:")
        for p in lineup:
            if p.starter:
                lines.append(f"    #{p.jersey} {p.name} ({p.position})")
    return "\n".join(lines)


def analyze_match(detail: MatchDetail, lang: str = "zh") -> dict:
    match_data = _format_match_data(detail)

    free_key = _get_key("OPENCODE_API_KEY")
    if free_key:
        for attempt in range(3):
            try:
                raw = _call_api(
                    key=free_key,
                    base_url="https://opencode.ai/zen/v1",
                    model="deepseek-v4-flash-free",
                    lang=lang,
                    match_data=match_data,
                    max_tokens=8192,
                )
                return _parse_json(raw)
            except Exception:
                if attempt < 2:
                    time.sleep(0.5)
                    continue
                traceback.print_exc()

    key = _get_key("SILICON_API_KEY")
    if not key:
        raise RuntimeError("AI 分析结果异常，请稍后重新尝试")

    raw = _call_api(
        key=key,
        base_url="https://api.siliconflow.cn/v1",
        model="deepseek-ai/DeepSeek-V4-Flash",
        lang=lang,
        match_data=match_data,
    )
    return _parse_json(raw)
