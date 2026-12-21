"""Single read-only tool turn followed by checked extractive generation."""
import logging
import re

from fastapi import HTTPException
from pydantic import BaseModel, ConfigDict, Field

from .agent import search_official_knowledge
from .local_llm import LocalLLM, ProviderError, TOOL
from .schemas import ChatRequest, ChatResponse, Citation
from .seed import curated
from .safety import emergency, normalize, outside_scope, required_sources, enough_context

log = logging.getLogger("ai_el.agent")


class AgentRequest(ChatRequest):
    retrieval: str = Field(default="semantic", pattern="^semantic$")


class Claim(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: str
    text: str


class Draft(BaseModel):
    model_config = ConfigDict(extra="forbid")
    claims: list[Claim] = Field(min_length=1, max_length=6)


def verified(rows, language):
    allowed = {d.id: d for d in curated() if d.language == language}
    evidence = {}
    for row in rows:
        doc = allowed.get(row["document_id"])
        if doc and row["excerpt"] == doc.text and all(
            row[k] == str(getattr(doc, k))
            for k in ("title", "publisher", "url", "section", "checked_at", "source_type")
        ):
            evidence[doc.id] = doc.text
    return evidence


# Narrow, deterministic navigation route; never presented as LLM generation.
GENERAL_HELP = re.compile(
    r"(?:куда (?:обратиться|обращаться|звонить) (?:при (?:домашнем|бытовом) насилии|в случае (?:домашнего|бытового) насилия)(?: в казахстане)?|"
    r"(?:қазақстанда )?тұрмыстық зорлық[- ]зомбылық (?:кезінде|болған жағдайда) қайда (?:хабарласуға болады|жүгіну керек|жүгінуге болады))\??"
)


POLICE_NUMBER = re.compile(
    r"(?:какой номер (?:телефона )?полиции(?: в казахстане)?|"
    r"(?:қазақстанда )?полицияның (?:телефон )?нөмірі қандай)\??"
)


def general_help(payload, store):
    text = normalize(payload.question)
    if store is None or outside_scope(text):
        return None
    if GENERAL_HELP.fullmatch(text):
        keys = ("help", "urgent")
    elif POLICE_NUMBER.fullmatch(text):
        keys = ("urgent",)
    else:
        return None
    if payload.top_k < len(keys):
        return None
    required = {f"{key}-{payload.language}" for key in keys}
    indexed = {d.id: d for d in store.list_documents()}
    docs = [d for d in curated() if d.id in required and indexed.get(d.id) == d]
    if len(docs) != len(required):
        return None
    citations = [Citation(**d.model_dump(mode="json"), document_id=d.id, excerpt=d.text) for d in docs]
    log.info("route=verified_navigation verified=%d", len(docs))
    return ChatResponse(answer="\n".join(f"[{i+1}] {d.text}" for i, d in enumerate(docs)),
                        language=payload.language, citations=citations, abstained=False,
                        retrieved_count=len(docs), mode="verified_navigation")


def run_agent(payload, store, model: LocalLLM):
    language = payload.language
    evidence = {}

    def abstain():
        text = ("Сенімді жауап беру үшін дерек жеткіліксіз." if language == "kk"
                else "Недостаточно подтверждений для надёжного ответа.")
        return ChatResponse(answer=text, abstained=True, language=language, citations=[],
                            retrieved_count=len(evidence), mode="grounded_agent")

    immediate = emergency(payload)
    if immediate:
        return immediate
    text = normalize(payload.question)
    required = required_sources(text, language)
    if outside_scope(text) or not required or len(required) > payload.top_k or not enough_context(text, required):
        return abstain()
    navigation = general_help(payload, store)
    if navigation:
        return navigation
    try:
        messages = model.search_call(payload.question, language)
        if not messages:
            return abstain()
        log.info("tool=%s event=start", TOOL)
        try:
            rows = search_official_knowledge(store, payload.question, language,
                                             payload.top_k, "semantic")
            evidence = {key: value for key, value in verified(rows, language).items()
                        if key in required}
        except Exception:
            log.warning("tool=%s event=failed", TOOL)
            raise HTTPException(503, "Evidence unavailable") from None
        log.info("tool=%s event=complete retrieved=%d verified=%d", TOOL, len(rows), len(evidence))
        if evidence.keys() != required:
            return abstain()
        draft = Draft.model_validate(model.generate(messages, evidence))
        selected = {}
        for claim in draft.claims:
            if claim.id not in evidence or claim.text not in re.split(
                r"(?<=[.!?])\s+", evidence[claim.id]
            ):
                return abstain()
            selected.setdefault(claim.id, set()).add(claim.text)
        # Complete a partial multi-topic draft only from the same verified retrieval.
        citations = []
        lines = []
        for doc in curated():
            if doc.id not in required:
                continue
            sentences = re.split(r"(?<=[.!?])\s+", doc.text)
            excerpt = doc.text
            if len(required) == 1 and doc.id.startswith("help-"):
                excerpt = " ".join(s for s in sentences if s in selected.get(doc.id, set()))
                if re.search(r"язык|тіл|ноч|түн|час|время|уақыт", text) and sentences[0] not in excerpt:
                    return abstain()
            citations.append(Citation(**doc.model_dump(mode="json"), document_id=doc.id,
                                      excerpt=excerpt))
            lines.append(f"[{len(lines)+1}] {excerpt}")
        numbers = set(re.findall(r"\b\d{3}\b", payload.question))
        if not numbers.issubset(re.findall(r"\b\d{3}\b", " ".join(lines))):
            return abstain()
        return ChatResponse(answer="\n".join(lines), language=language, citations=citations,
                            abstained=False, retrieved_count=len(evidence), mode="grounded_agent")
    except TimeoutError:
        raise HTTPException(504, "Local model timeout") from None
    except ProviderError:
        raise HTTPException(503, "Local model unavailable") from None
    except (ValueError, KeyError, TypeError, AttributeError, IndexError):
        return abstain()
