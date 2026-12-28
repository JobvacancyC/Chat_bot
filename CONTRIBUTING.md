# Contributing to Hagez (ሓገዝ)

Thank you for helping improve this project. The most valuable contributions are:

- Reviewing Tigrigna phrases for naturalness and accuracy
- Having a lawyer verify the legal answers
- Having a mental health professional review the health and crisis answers
- Verifying the emergency phone numbers (991, 907, 6244) are correct and current

---

## How to add or edit content (no Python needed)

All questions, answers, phone numbers, and crisis texts live in one file:

```
data/intents.json
```

Restart `python app.py` after any edit to reload the data.

---

## `intents.json` structure

The file has three top-level keys: `config`, `sources`, and `intents`.

---

### `config`

Holds phone numbers, safety trigger phrases, crisis responses, and the fallback message.
Edit these without touching any Python code.

```jsonc
"config": {
  "phones": {
    "police":        "991",
    "ambulance":     "907",
    "support":       "6244",
    "support_hours_ti": "...",   // displayed in Tigrigna crisis messages
    "support_hours_en": "..."    // displayed in English crisis messages
  },

  // Phrases that trigger the self-harm crisis response immediately,
  // before the classifier runs. Add more if you find gaps.
  "self_harm_phrases_ti": ["ክመውት", ...],
  "self_harm_phrases_en": ["suicide", "kill myself", ...],

  // Phrases that trigger the immediate-danger crisis response.
  "danger_phrases_ti": ["ክቐትለኒ", ...],
  "danger_phrases_en": ["kill me", "in danger", ...],

  // If a rape_medical message also contains one of these words,
  // the intent is promoted to child_abuse.
  "child_words": ["ቆልዓ", "my child", ...],

  // What the bot says in a self-harm or danger situation.
  "crisis": {
    "self_harm": { "ti": "...", "en": "..." },
    "danger":    { "ti": "...", "en": "..." }
  },

  // What the bot says when it does not understand the message.
  "fallback": { "ti": "...", "en": "..." }
}
```

---

### `sources`

A flat dictionary mapping short keys to URLs or citation strings.
Intents reference these keys in their `"source"` field.

```jsonc
"sources": {
  "code":     "https://...",   // Ethiopian Criminal Code
  "harambee": "https://...",
  "adu":      "https://...",
  "unfpa":    "https://...",
  "who":      "WHO clinical guidance on post-rape care ..."
}
```

To add a new source, add a new key/value pair here, then reference the key
in the intent's `"source"` field.

---

### `intents`

An array of intent objects. Each object has this shape:

```jsonc
{
  "id": "unique_snake_case_id",

  // Training phrases in Tigrigna — the more the better.
  // The classifier matches user input against these.
  "examples_ti": ["ሰብኣየይ ይወቕዓኒ", ...],

  // Training phrases in English.
  "examples_en": ["my husband beats me", ...],

  // The answer shown to the user (Tigrigna).
  "answer_ti": "...",

  // The answer shown to the user (English).
  "answer_en": "...",

  // Comma-separated source keys from the "sources" dict above.
  // Use "" (empty string) if there is no source to cite.
  // Example: "code,adu"  or  "who,harambee"  or  ""
  "source": "code,adu"
}
```

**The `"source"` field format** — this is the most common point of confusion:
- It is a **comma-separated string** of keys, not an array.
- Each key must exist in the top-level `"sources"` dictionary.
- Leave it as `""` if the answer has no external source.

---

## Adding a new intent

1. Add a new object to the `"intents"` array.
2. Give it a unique `"id"` in `snake_case`.
3. Write at least 5–8 `examples_ti` and `examples_en` phrases covering different ways a user might ask.
4. Write clear, non-diagnostic `answer_ti` and `answer_en` texts.
5. Set `"source"` to the relevant key(s) or `""`.
6. Restart the app and test it with `python evaluate.py`.

## Editing an existing intent

Find the intent by its `"id"` and edit `answer_ti` or `answer_en` directly.
You can also add more example phrases to improve classification accuracy.

## Running the classifier tests

```bash
python evaluate.py
```

This prints a score for each test message and a final accuracy count.
Add new test messages to `evaluate.py` when you add new intents.

---

## Code changes

- Follow the existing style: stdlib only, no external packages.
- Keep `app.py` for HTTP concerns only; keep NLP logic in `chatbot.py`.
- Run `python evaluate.py` before submitting a pull request.
