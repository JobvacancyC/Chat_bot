"""Tigrigna / English support chatbot: safety rules + TF-IDF nearest-example classifier."""
import json, math, re, unicodedata
from collections import Counter
from pathlib import Path

DATA = Path(__file__).parent / "data" / "intents.json"
THRESHOLD = 0.22   # below this similarity the bot admits it did not understand

# Crime takes priority: if a message reports a crime AND something else (for
# example a headache), the matching crime topic is answered.
CRIME_IDS = {"domestic_violence", "rape_medical", "rape_law", "marital_rape",
             "child_abuse", "child_self", "forced_marriage", "physical_assault",
             "threats", "female_genital_mutilation", "human_trafficking",
             "sexual_harassment", "theft_robbery"}

def _family(src, dst):
    """Map one Ge'ez consonant family (8 code points) onto another."""
    return {ord(src) + i: ord(dst) + i for i in range(8)}

# Only merge spellings that sound the same in Tigrigna. ሀ/ሐ and አ/ዐ are
# distinct sounds in Tigrigna (unlike Amharic), so they are NOT merged.
NORMALIZE = {**_family("ሠ", "ሰ"), **_family("ፀ", "ጸ"), **_family("ኀ", "ሀ")}

def normalize(text):
    text = unicodedata.normalize("NFC", text).lower().translate(NORMALIZE)
    text = re.sub(r"[^\w\s]|[፠-፨_]", " ", text)
    return " ".join(text.split())

# Generic question/filler words carry no topic signal. Removing them stops
# messages like "what should I do" from being pulled toward whichever intent
# happens to contain those words in its examples.
STOP_WORDS = {
    # Tigrigna question/filler words
    "እንታይ", "ከመይ", "ክገብር", "ይገብር", "ጌረ", "ክብል", "ይብል", "እዩ", "እያ", "ዶ", "ኣበይ", "ኣሎ", "ዝኾነ",
    # English question/filler words
    "what", "how", "do", "does", "did", "is", "are", "the", "a", "an", "to", "i", "me", "my",
    "can", "should", "would", "please", "tell", "about",
    "and", "he", "she", "they", "it", "we", "with", "was", "were", "am", "at", "in", "on", "of",
    "for", "you", "your", "night", "someone",
}

def features(text):
    """Words plus character 2-4 grams (copes with Tigrigna prefixes and suffixes)."""
    feats = []
    for word in normalize(text).split():
        if word in STOP_WORDS:
            continue
        feats.append("w:" + word)
        padded = f" {word} "
        for n in (2, 3, 4):
            feats += [padded[i:i + n] for i in range(len(padded) - n + 1)]
    return Counter(feats)


class Chatbot:
    def __init__(self, path=DATA):
        data = json.loads(Path(path).read_text(encoding="utf-8"))

        # --- load config (phone numbers, crisis texts, safety phrases) ---
        cfg = data["config"]
        self.crisis = cfg["crisis"]
        self.fallback = cfg["fallback"]
        self.child_words = cfg["child_words"]
        # Safety rules run BEFORE the classifier so urgent messages are never
        # missed because of a low score. They deliberately err on the side of
        # showing help.
        self._self_harm = cfg["self_harm_phrases_ti"] + cfg["self_harm_phrases_en"]
        self._danger    = cfg["danger_phrases_ti"]    + cfg["danger_phrases_en"]
        # (crime reporting words, crime topics allowed to answer) — see classify()
        self.crime_rules = [(r["words"], r["topics"]) for r in cfg["crime_rules"]]
        self.family_words = cfg["family_words"]

        # --- load intents and build TF-IDF vectors ---
        self.sources = data["sources"]
        self.intents = {i["id"]: i for i in data["intents"]}
        docs = [(i["id"], features(x)) for i in data["intents"]
                for x in i["examples_ti"] + i["examples_en"]]
        df = Counter(f for _, c in docs for f in c)
        self.idf = {f: math.log((1 + len(docs)) / (1 + n)) + 1 for f, n in df.items()}
        self.default_idf = math.log(1 + len(docs)) + 1
        self.vectors = [(label, self._vector(c)) for label, c in docs]

    def _vector(self, counts):
        v = {f: (1 + math.log(n)) * self.idf.get(f, self.default_idf) for f, n in counts.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {f: x / norm for f, x in v.items()}

    def classify(self, text):
        q = self._vector(features(text))
        best = {}
        for label, v in self.vectors:
            score = sum(w * v.get(f, 0.0) for f, w in q.items())
            best[label] = max(score, best.get(label, 0.0))
        label = max(best, key=best.get)
        clean = normalize(text)
        if label == "physical_assault" and any(normalize(w) in clean for w in self.family_words):
            label = "domestic_violence"
        if label not in CRIME_IDS and label != "supporting_other":
            for words, topics in self.crime_rules:
                found = [k for k in topics if k in best and k in self.intents]
                if found and any(normalize(w) in clean for w in words):
                    top = max(found, key=best.get)
                    # A crime message that names a husband or family context
                    # is domestic violence rather than generic assault.
                    if "domestic_violence" in found and any(
                            normalize(w) in clean for w in self.family_words):
                        top = "domestic_violence"
                    # The word list already shows a crime, so report a passing score.
                    return top, max(best[top], THRESHOLD)
        return label, best[label]

    def urgent(self, text):
        t = normalize(text)
        for kind, phrases in (("self_harm", self._self_harm), ("danger", self._danger)):
            if any(normalize(p) in t for p in phrases):
                return kind
        return None

    def reply(self, text, lang="ti"):
        lang = lang if lang in ("ti", "en") else "ti"
        kind = self.urgent(text)
        if kind:
            return {"intent": kind, "urgent": True, "text": self.crisis[kind][lang], "sources": []}
        label, score = self.classify(text)
        if label == "rape_medical" and any(normalize(w) in normalize(text) for w in self.child_words):
            label = "child_abuse"
        if score < THRESHOLD or label == "unknown":
            return {"intent": "unknown", "urgent": False, "text": self.fallback[lang], "sources": []}
        intent = self.intents.get(label)
        if intent is None:
            return {"intent": "unknown", "urgent": False, "text": self.fallback[lang], "sources": []}
        sources = [self.sources[k] for k in intent["source"].split(",") if k]
        return {"intent": label, "urgent": False, "text": intent["answer_" + lang],
                "sources": sources, "score": round(score, 2)}
