def clean_text(value):
    if value is None:
        return ""
    return str(value).strip()

def normalize_signal(raw):
    title = clean_text(raw.get("title"))
    summary = clean_text(raw.get("summary") or raw.get("content"))
    url = clean_text(raw.get("url") or raw.get("link"))
    source = clean_text(raw.get("source")) or "unknow"

    if not title:
        title = summary[:80] if summary else "Untitled Signal"
    
    return {
        "title": title,
        "summary": summary,
        "url": url,
        "source" : source,

    }

def normalize_signals(raw_signals):
    normalized = []
    
    for raw in raw_signals:
        normalized.append(normalize_signal(raw))
    return normalized

def build_dedupe_key(signal):
    if signal["url"]:
        return "url::" + signal["url"].lower()
    return "title::" + signal["title"].lower()

def dedupe_signals(signals):
    seen = set()
    deduped = []

    for signal in signals:
        key = build_dedupe_key(signal)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(signal)
    
    return deduped

def score_signal(signal):
    score = 0
    title = signal["title"].lower()
    source = signal["source"].lower()

    if source == "official":
        score +=  30
    if source == "github":
        score += 20
    if len(signal["summary"]) > 80:
        score += 20
    if "agent" in title:
        score += 20
    if "ipenai" in title:
        score += 20

    return score

def attach_scores(signals):
    scored = []

    for signal in signals:
        item = dict(signal)
        item["score"] = score_signal(signal)
        scored.append(item)
    
    return scored

def filter_signals(signals, min_score = 40):
    return [signal for signal in signals if signal["score"] >= min_score]

def rank_signals(signals):
    return sorted(signals, key=lambda signal: signal["score"], reverse = True)

from datetime import datetime

def build_daily_radar(signals):
    return{
        "date":datetime.now().strftime("%Y-%m-%d"),
        "signal_count":len(signals),
        "signals": signals,
    }

import json
from pathlib import Path
def save_json(path,data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding ="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def main ():
    raw_signals =[
        {
            "title": "OpenAI releases new agent tooling",
            "summary": "Developers can build more reliable agent workflows.",
            "url":"https://example.com/openai-agent",
            "source": "official",
        } 
    ]

    print(clean_text(" hello AI Radar "))
    print(" hello AI Radar ")
    result = normalize_signal(raw_signals[0])
    print(result)
    result_1 = normalize_signals(raw_signals)
    print(result_1)
    result_2 = dedupe_signals(raw_signals)
    print(result_2)
    score = score_signal(raw_signals[0])
    print(score)
    score_1 = attach_scores(raw_signals)
    print(score_1)
    filter = filter_signals(score_1,min_score=40)
    print(filter)
    rank = rank_signals(filter)
    print("rank is", rank)
    Daily = build_daily_radar(rank)
    print("Daily is",Daily)
    Json= save_json("data/daily_radar.json",Daily)
    print("Json generated at:",Json)

if __name__ == "__main__":
    main()

