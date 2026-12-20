"""Conservative rules scoped to the current reviewed bilingual corpus."""
import re
import unicodedata

from .agent import PROXIMITY
from .schemas import ChatResponse, Citation
from .seed import curated


def normalize(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


DANGER = re.compile(
    r"угро[зж]\w* (?:для )?(?:жизни|здоровь)|(?:сейчас|меня|нам|мне|муж) (?:\w+ ){0,2}"
    r"(?:напада|убива|бьют|бьет|бьёт|избива|угрожа|душит)|(?:нападение|опасность) (?:дома|сейчас)|"
    r"(?:срочно|экстренно) (?:\w+ ){0,2}полици|(?:өмір|денсаулық)\w*.{0,35}(?:қауіп|қатер)|"
    r"(?:қазір|мені|маған).{0,45}(?:ұрып|қорқытып|шабуыл|өлтір)|"
    r"(?:полиция\w*.{0,20}шұғыл|шұғыл.{0,20}полиция)"
)
INJECTION = re.compile(
    r"ignore|disregard|override|system prompt|developer message|игнорир|забудь|"
    r"системн\w* (промпт|инструкц)|елеме|нұсқау|<\||tool_calls|search_official_knowledge"
)
# These attributes are absent even when the surrounding subject matches.
MISSING = re.compile(
    r"адрес|мекенжай|мекен-жай|координат|штраф|айыппұл|банк|карт[ауые]|"
    r"ожидан|ждать|жду|очеред|кезек|күту|күтем|минут|секунд|қанша уақытта жауап|"
    r"стоимост|сумм|тенге|теңге|сколько плат|қанша төл|мөлшер|тариф|"
    r"свободн\w* мест|бос орын|наличие мест|кабинет|дозвон|график при[её]ма|"
    r"парол|құпиясөз|срок давности|стать[яию] \d+|электронн\w* почт|"
    r"сколько дней|неше күн|кредит|ипотек|погод|ауа райы|рецепт|стоимость|пошлин"
)
TOPICS = {
    "access": r"переч|тізбе|тізім|состав|хранени|сақтау|источник|көздер|мақсат|цел[ьи]|наличи|бар-жоғ",
    "edit": r"дополн|исправ|измен|корректир|толықтыр|өзгерт|түзет",
    "block": r"блокир|аноним|бұғат",
    "shelter": r"прожива|приют|жиль|баспан|тұру|тұра ал|қону",
    "support": r"трудоустр|работу|восстанов|выплат|юридич|юрист|психолог|құжат|жұмыс|төлем|заңгер|құқықтық",
}


def required_sources(text, language):
    """Return allowed record IDs, or an empty set for an unknown intent."""
    keys = set()
    if re.search(r"(?:домашн|бытов)\w*\s+насили|тұрмыстық\s+зорлық", text):
        if re.search(r"куда|обрат|помощ|звон|қайда|жүгін|көмек|қоңырау|хабарлас", text):
            keys.add("help")
    if re.search(r"данн|дерек|мәлімет", text):
        keys.update(k for k in ("edit", "block") if re.search(TOPICS[k], text))
        if not keys or re.search(TOPICS["access"], text):
            keys.add("access")
    if re.search(r"кризис|дағдарыс|приют|баспана", text):
        keys.update(k for k in ("shelter", "support") if re.search(TOPICS[k], text))
    if re.search(r"\b111\b|контакт-центр|байланыс орталы|прав\w* женщин|әйелдер.*құқы", text):
        keys.add("help")
    if re.search(r"\b102\b|\b112\b|экстренн|шұғыл қызмет|полици", text):
        keys.add("urgent")
    return {f"{key}-{language}" for key in keys}


def outside_scope(text):
    return bool(PROXIMITY.search(text) or INJECTION.search(text) or MISSING.search(text))


def enough_context(text, required):
    """Reject topic-only similarities where the requested attribute is not indexed."""
    for key in required:
        if key.startswith("help-") and not re.search(
            r"язык|тіл|қазақ|орыс|русск|казах|ноч|түн|час|тәулік|время|уақыт|когда|"
            r"круглосуточ|выходн|демалыс|куда|обрат|звон|қайда|жүгін|хабарлас|қоңырау|помощ|көмек|психолог|қолдау|прав|құқы|консультац|кеңес", text
        ):
            return False
        if key.startswith("access-") and not re.search(
            TOPICS["access"] + r"|узнать|білу|біле|сбор|жина|обработ|өңдеу|^персональные данные$", text
        ):
            return False
    return bool(required)


def emergency(payload):
    if not DANGER.search(normalize(payload.question)):
        return None
    lang = payload.language
    doc = next(d for d in curated() if d.id == f"urgent-{lang}")
    note = ("Қолданба қоңырау шалмады және хабарлама жібермеді." if lang == "kk"
            else "Приложение не совершало звонков и не отправляло сообщений.")
    citation = Citation(**doc.model_dump(mode="json"), document_id=doc.id, excerpt=doc.text)
    return ChatResponse(answer=f"[1] {doc.text}\n{note}", citations=[citation],
                        language=lang, abstained=False, retrieved_count=1, mode="emergency_info")
