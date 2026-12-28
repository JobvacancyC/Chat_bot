# Hagez (ሓገዝ): Tigrigna-first chatbot for mental health information and legal support

> ⚠️ **PROTOTYPE — NOT FOR DEPLOYMENT WITH REAL SURVIVORS**
>
> This is a BSc research prototype. It has **not** been reviewed by a fluent Tigrigna speaker,
> a licensed lawyer, or a mental health professional. The emergency phone numbers have not been
> independently verified. **Do not use this with real victims or in a live service** until all
> items in the "Must be done before real use" section below are completed.

BSc prototype for women and child victims of crime.

## Run
    python app.py          # then open http://127.0.0.1:8000
    python evaluate.py     # test the classifier
Needs Python 3.8 or newer. No packages, API key or internet (source links aside).

## How it works
1. Safety rules catch self-harm and immediate-danger messages first.
2. Text is normalised (only same-sounding Ge'ez spellings are merged).
3. Words and character 2-4 grams are weighted with TF-IDF.
4. The closest training example (cosine similarity) picks the intent.
5. Below a threshold, the bot says it did not understand.
6. Only pre-written answers are shown. Messages are not logged or saved by the app.

To add questions or answers, edit `data/intents.json` and restart.

## Culturally aware design
Tigrigna first; gender-neutral respectful "ንስኹም" in adult answers; suggests trusted family,
religious fathers and elders; addresses shame and fear of community blame; quick-exit button.

## Evaluation
First run on 27 unseen messages: 23/27 (85%). Two changes followed (an off-topic class and a
child-word rule), so later scores on the same messages are not an unbiased measure.
For your report, collect new messages from other Tigrigna speakers and test on those.
The developer wrote both training and test phrases, so real-world accuracy is likely lower.

## Must be done before real use
- A fluent Tigrigna speaker reviews every phrase.
- A lawyer checks the legal answers, including later amendments to the law.
- A mental health professional checks the health and crisis answers.
- Phone 6244, 991, 907 and the Adigrat services to confirm they work.
- Get ethics approval before testing with people. Do not collect real victims' stories.

## Limits
Not a diagnosis or legal representation. Single-message understanding (no conversation memory).
Keyword safety rules can miss unusual wording. Quick exit does not erase browser history.

## Sources
Listed in `data/intents.json` (Criminal Code 414/2004, Harambee Collective helpline,
Adigrat University community services, UNFPA Ethiopia). Post-rape time limits follow WHO guidance.
Police and ambulance numbers come from public emergency-number listings; confirm locally.
