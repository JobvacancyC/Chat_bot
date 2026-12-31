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
 ("እናሐመኒ እዩ እንታይ ክገብር","domestic_violence"),
 ("ወዲ ቤትና ሰሪሮምኒ","theft_robbery"),
 ("i was robbed on the street","theft_robbery"),
 ("ሰብኣየይ ኣፈራሪሑኒ እዩ","threats"),
 ("he threatened to hurt my family","threats"),
 ("ኣብ ስራሕ ይሰቓዕረኒ ኣሎ","sexual_harassment"),
 ("ንጓለይ ልምድ እዮም ዘቕርፉዋ","female_genital_mutilation"),
 ("is fgm illegal","female_genital_mutilation"),
 ("ፓስፖርተይ ወሲዶምኒ ንወጻእ ዓለም ክሳብኡ እዮም","human_trafficking"),
 ("someone attacked me at night","physical_assault"),
 ("ሓደ ሰብ ኣብ ጎደና መታኒ","physical_assault"),
 ("ራሲ የሕመኒ","physical_health"),
 ("i have a headache","physical_health"),
 ("ሓዘን ይስምዓኒ እሞ ድቃስ የብለይን","sadness+sleep"),
 ("ራዕዲ ይመጸኒ","panic_attack"),
 ("i have panic attacks","panic_attack"),
 ("ብሃንደበት ትንፋስ ይሓጽረኒ","panic_attack"),
 ("ዝፈትዎ ሰብ ሞይቱኒ","grief"),
 ("i am grieving","grief"),
 ("ድሕሪ ወሊድ ሓዘን ይስምዓኒ","postpartum_depression"),
 ("i cannot bond with my baby","postpartum_depression"),
 ("ጫት ከቋርጽ ኣይከኣልኩን","substance_use"),
 ("i drink too much","substance_use"),
 ("ሕማም ርእሲ","physical_health"),
 ("ዓሶ ሒዙኒ","physical_health"),
 ("ሰዓል ኣለኒ","physical_health"),
 ("ረስኒ ኣለኒ","physical_health"),
 ("ውጽኣት ኣለኒ","physical_health"),
 ("ብጉንፋ ተሰናንኩ","general_health"),
 ("ብታይፎይድ ተሰናንኩ","general_health"),
 ("ራሲ የሕመኒ እሞ ሰብኣየይ ወቒዑኒ","domestic_violence"),
 ("my head aches and my husband beat me","domestic_violence"),
]
if __name__ == "__main__":
    bot, ok = Chatbot(), 0
    for text, want in TESTS:
        got = bot.reply(text)["intent"]
        ok += got == want
        if got != want:
            print(f"MISS  {text!r}: expected {want}, got {got}")
    print(f"Accuracy: {ok}/{len(TESTS)} = {100*ok/len(TESTS):.1f}%")
