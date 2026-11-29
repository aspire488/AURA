"""Focused deterministic tests for AURA's regex knowledge extractor."""

from app.knowledge.extractor import extract
from app.memory.memory import Memory, MemoryType


def make_memory(content: str, *, summary: str = "") -> Memory:
    return Memory(
        observation_id="observation-test",
        identity_id="identity-test",
        memory_type=MemoryType.EPISODIC,
        summary=summary,
        content=content,
    )


def test_extracts_identity_fact_from_first_person_statement() -> None:
    facts = extract(make_memory("I use Python."))

    assert len(facts) == 1
    fact = facts[0]
    assert (fact.subject, fact.predicate, fact.object) == (
        "identity-test",
        "uses",
        "Python",
    )
    assert fact.identity_id == "identity-test"
    assert fact.source_memory_ids


def test_extracts_fallback_statement_instead_of_silently_dropping_it() -> None:
    facts = extract(make_memory("The deployment completed successfully."))

    assert len(facts) == 1
    assert facts[0].subject == "identity-test"
    assert facts[0].predicate == "says"
    assert facts[0].object == "The deployment completed successfully"
    assert facts[0].metadata["source"] == "fallback"


def test_deduplicates_repeated_facts_within_one_memory() -> None:
    facts = extract(make_memory("I use Python.\nI use Python."))

    assert len(facts) == 1


def test_empty_memory_produces_no_knowledge() -> None:
    assert extract(make_memory("")) == []
