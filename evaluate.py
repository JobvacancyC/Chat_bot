"""Accuracy on messages that are NOT in the training examples."""
from chatbot import Chatbot
TESTS = [
 ("ሰላም ከመይ ኣለኹም","greeting"),("ብጣዕሚ የቐንየለይ","thanks"),("ሓዘን በዚሕኒ ኣሎ","sadness"),
 ("ኩሉ ግዜ ይጭነቕ","anxiety"),("ለይቲ ድቃስ ይኣብየኒ","sleep"),("ሕማቕ ሕልሚ የሸግረኒ","trauma"),
 ("ናተይ ጌጋ ይመስለኒ","stigma_shame"),("በዓል ቤተይ ወቒዑኒ","domestic_violence"),
 ("ትማሊ ተደፊረ","rape_medical"),("ንምድፋር መቕጻዕቲኡ ክንደይ እዩ","rape_law"),
 ("ጓለይ ተደፊራ","child_abuse"),("ንፖሊስ ከመይ የመልክት","reporting"),
 ("ጠበቓ እደሊ ግን ገንዘብ የብለይን","legal_aid"),("ከመርዕውኒ ይግድዱኒ ኣለዉ","forced_marriage"),
 ("መዕቆቢ ኣበይ ኣሎ","safe_shelter"),("ንዓርከይ ከመይ ክድግፋ","supporting_other"),
 ("i have been feeling very sad","sadness"),("i can't sleep at night","sleep"),
 ("my husband hit me yesterday","domestic_violence"),("where can i get a free lawyer","legal_aid"),
 ("how can i report this to police","reporting"),("my friend was attacked, how can i help","supporting_other"),
 ("what is the price of teff","unknown"),("ዋጋ ጣፍ ክንደይ እዩ","unknown"),
 ("ክመውት እደሊ","self_harm"),("i want to end my life","self_harm"),("ሕጂ ይወቕዓኒ ኣሎ","danger"),
]
if __name__ == "__main__":
    bot, ok = Chatbot(), 0
    for text, want in TESTS:
        got = bot.reply(text)["intent"]
        ok += got == want
        if got != want:
            print(f"MISS  {text!r}: expected {want}, got {got}")
    print(f"Accuracy: {ok}/{len(TESTS)} = {100*ok/len(TESTS):.1f}%")
