"""TTAS reference level from a rule table (#115).

The LLM never outputs a level; the nurse decides 檢傷級數. Only criteria a report value can
decide are rules (SpO2 bands, core temperature); every other criterion needs the nurse's
judgment and is listed.

Source (#143): 急診五級檢傷分類基準（成人非外傷）, Ministry of Health and Welfare, as amended
108.6.11: https://dep.mohw.gov.tw/doma/cp-5037-57687-106.html (index of all revisions:
https://dep.mohw.gov.tw/doma/lp-5037-106-1-20.html). The 108.6.11 amendment changed only A041011
and A041017 (stroke symptom onset, 4.5 h to 6 h); the four complaints here (A0101, A0103, A0202,
A1302) are unchanged, so these rows are current. Codes equal the table's 編碼 column. Only the
rows used are kept here; the PDF stays out of the repository. A clinician has not yet checked them.
"""

import re

# Kept in the audit beside every level the nurse enters (#142).
TABLE_VERSION = "急診五級檢傷分類基準（成人非外傷）108.6.11 修正"

SPO2 = "measurement.vitals.spo2"
TEMP = "measurement.vitals.temp_c"

# (criterion, level, rule): rule = (field, low, high), inclusive;
# None = needs the nurse's judgment.
# Rows keep the official table's order, so their codes (A0101 row 10 = A010110) equal its 編碼.
_SHARED_TOP = [
    ("重度呼吸窘迫(<90%)", 1, (SPO2, 0, 89.99)),
    ("休克", 1, None),
    ("無意識(GCS3-8)", 1, None),
]
_SHARED_MID = [
    ("中度呼吸窘迫(<92%)", 2, (SPO2, 90, 91.99)),
    ("血行動力循環不足", 2, None),
    ("意識程度改變(GCS9-13)", 2, None),
    ("發燒(免疫功能缺陷)", 2, None),
    (
        "發燒疑似敗血症，伴隨任一徵象(中度呼吸窘迫、血行動力循環不足或意識程度改變)"  # noqa: E501
        "及 SIRS 的條件≥3",
        2,
        None,
    ),
]
MILD = ("輕度呼吸窘迫(92-94%)", 3, (SPO2, 92, 94))
UNUSUAL = ("血壓或心跳有異於病人之平常數值，但血行動力穩定", 3, None)
ILL = ("發燒(看起來有病容)", 3, None)
WELL = ("發燒(看起來無病容)", 4, None)


def _rows(prefix, rows):
    return [
        (f"{prefix}{i:02d}", text, level, rule) for i, (text, level, rule) in enumerate(rows, 1)
    ]


COMPLAINTS = {
    "A0101": {
        "name": "呼吸短促",
        "synonyms": ["呼吸短促", "呼吸困難", "呼吸急促", "喘", "氣促", "吸不到氣"],
        "criteria": _rows(
            "A0101",
            _SHARED_TOP
            + [_SHARED_MID[0], ("氣喘且 PEFR 為<40%的預期值(重度)", 2, None)]
            + _SHARED_MID[1:]
            + [MILD, ("氣喘且 PEFR 為 40-60%的預期值(中度)", 3, None), UNUSUAL, ILL]
            + [("氣喘且 PEFR 為>60%的預期值(輕度)", 4, None), WELL, ("無呼吸窘迫徵象", 4, None)],
        ),
    },
    "A0103": {
        "name": "咳嗽",
        "synonyms": ["咳嗽", "咳痰", "乾咳"],
        "criteria": _rows(
            "A0103",
            _SHARED_MID
            + [MILD, UNUSUAL, ILL, WELL]
            + [("急性咳嗽，生命徵象正常", 4, None)]
            + [("慢性咳嗽，生命徵象正常，無發燒，無疼痛不適", 5, None)],
        ),
    },
    "A0202": {
        "name": "胸痛/胸悶",
        "synonyms": ["胸痛", "胸悶", "胸口痛", "胸口悶", "胸部疼痛"],
        "criteria": _rows(
            "A0202",
            _SHARED_TOP
            + _SHARED_MID
            + [("急性中樞重度疼痛(8-10)", 2, None), ("疑似心因性胸痛/胸悶", 2, None)]
            + [("急性撕裂性疼痛", 2, None), MILD, UNUSUAL, ILL]
            + [("急性中樞中度疼痛(4-7)", 3, None), ("急性周邊重度疼痛(8-10)-肋膜性/胸壁", 3, None)]
            + [WELL, ("急性中樞輕度疼痛(<4)", 4, None)]
            + [("急性周邊中度疼痛(4-7)-肋膜性/胸壁", 4, None)]
            + [("急性周邊輕度疼痛(<4)-肋膜性/胸壁", 5, None)],
        ),
    },
    "A1302": {
        "name": "發燒/畏寒",
        "synonyms": ["發燒", "畏寒", "發冷", "發熱"],
        "criteria": _rows(
            "A1302",
            _SHARED_TOP
            + [("中樞體溫>41℃", 1, (TEMP, 41.01, 99))]
            + _SHARED_MID
            + [("紫斑或瘀斑，病容明顯", 2, None), MILD, UNUSUAL, ILL, WELL],
        ),
    },
}

NOTE = "TTAS 參考級數由程式依主訴與生命徵象查表，僅供參考；檢傷級數由護理師決定"  # noqa: E501


# Criteria every complaint shares (respiratory distress, shock, consciousness, fever...).
SHARED_TEXTS = {t for t, _, _ in _SHARED_TOP + _SHARED_MID + [MILD, UNUSUAL, ILL, WELL]}


# #141: a complaint the patient denies (沒有喘, 否認胸痛、發燒) is not matched. A denial covers the
# words right after it: other complaint words, list joiners and a few fillers, never other words
# (沒有發燒很喘: 喘 is not denied). Clauses end at punctuation or 但/可是.
NEGATION = re.compile(r"否認|沒有|沒|無|不|未")
CLAUSE = re.compile(r"[，,。；;！!？?\s]|但是|但|可是")
BETWEEN = re.compile(r"[、及和或跟與]|有|再|會|明顯|任何|什麼")
ALL_SYNONYMS = sorted(
    {w for c in COMPLAINTS.values() for w in c["synonyms"]}, key=len, reverse=True
)


def _denied(clause_before):
    """True when the text just before a complaint word in its clause is a denial."""
    cues = list(NEGATION.finditer(clause_before))
    if not cues:
        return False
    rest = clause_before[cues[-1].end() :]
    for word in ALL_SYNONYMS:
        rest = rest.replace(word, "")
    return not BETWEEN.sub("", rest)


def _mentions(text, synonyms):
    """True when a synonym appears at least once without being denied."""
    for clause in CLAUSE.split(text):
        for word in synonyms:
            for m in re.finditer(re.escape(word), clause):
                if not _denied(clause[: m.start()]):
                    return True
    return False


def _value(fields, path):
    v = fields.get(path)
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def reference(chief_complaint, vitals):
    """Look up the TTAS reference level.

    chief_complaint: text (AI draft or nurse-confirmed). vitals: {field path: number}.
    Returns status "matched" (a numeric criterion decides a level), "needs_assessment"
    (only criteria the nurse must judge remain), "unknown_complaint" or "no_complaint".
    Never guesses a level.
    """
    base = {
        "level": None,
        "complaint": None,
        "criterion": None,
        "matched_complaints": [],
        "to_assess": [],
        "note": NOTE,
        "table_version": TABLE_VERSION,
    }
    if not isinstance(chief_complaint, str) or not chief_complaint.strip():
        return {**base, "status": "no_complaint"}
    codes = [c for c, spec in COMPLAINTS.items() if _mentions(chief_complaint, spec["synonyms"])]
    if not codes:
        return {**base, "status": "unknown_complaint"}

    best = None  # (level, complaint code, criterion)
    for code in codes:
        for crit_code, text, level, rule in COMPLAINTS[code]["criteria"]:
            if rule is None:
                continue
            field, low, high = rule
            value = _value(vitals, field)
            if value is not None and low <= value <= high and (best is None or level < best[0]):
                best = (level, code, {"code": crit_code, "text": text, "level": level})

    limit = best[0] if best else 6
    judged = {}
    for code in codes:
        for _, text, level, rule in COMPLAINTS[code]["criteria"]:
            if rule is None and level < limit and (text not in judged or level < judged[text]):
                judged[text] = level
    # The complaint's own criteria first (the screen shows the first few), then the shared ones;
    # each group by level, then in table order (dicts keep insertion order and sorted() is stable).
    to_assess = [
        {"text": t, "level": lv, "specific": t not in SHARED_TEXTS} for t, lv in judged.items()
    ]
    to_assess.sort(key=lambda c: (not c["specific"], c["level"]))
    out = {
        **base,
        "matched_complaints": [{"code": c, "name": COMPLAINTS[c]["name"]} for c in codes],
        "to_assess": to_assess,
    }
    if best is None:
        return {**out, "status": "needs_assessment"}
    level, code, criterion = best
    return {
        **out,
        "status": "matched",
        "level": level,
        "criterion": criterion,
        "complaint": {"code": code, "name": COMPLAINTS[code]["name"]},
    }
