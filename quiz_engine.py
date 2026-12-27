import random
from dataclasses import dataclass

from quiz_models import (
    ConceptualQuizQuestion,
    DifficultyTier,
    PhysiologyTopicId,
    TopicQuizAttempt,
)

CONFIDENCE_WEIGHTS = {"guess": 0.5, "unsure": 0.8, "certain": 1.0}


@dataclass(frozen=True)
class TagStat:
    tag: str
    error_rate: float
    count: int


@dataclass(frozen=True)
class MasteryReport:
    accuracy: float
    overconfidence_rate: float  # share of all attempts that were "certain" but wrong
    weakest_tags: list[TagStat]  # only tags with at least one error, worst first


def filter_and_shuffle_questions(
    questions: list[ConceptualQuizQuestion],
    topic_id: PhysiologyTopicId | None = None,
    difficulty_tier: DifficultyTier | None = None,
    seed: int | None = None,
) -> list[ConceptualQuizQuestion]:
    filtered = [
        q for q in questions
        if (topic_id is None or q.topic_id == topic_id)
        and (difficulty_tier is None or q.difficulty_tier == difficulty_tier)
    ]
    random.Random(seed).shuffle(filtered)
    return filtered


def compute_weighted_score(attempts: list[TopicQuizAttempt]) -> float:
    total = sum(CONFIDENCE_WEIGHTS[a.confidence] for a in attempts)
    earned = sum(CONFIDENCE_WEIGHTS[a.confidence] for a in attempts if a.is_correct)
    return earned / total if total else 0.0


def build_mastery_report(
    questions: list[ConceptualQuizQuestion],
    attempts: list[TopicQuizAttempt],
) -> MasteryReport:
    by_id = {q.id: q for q in questions}
    known = [a for a in attempts if a.question_id in by_id]
    total = len(known) or 1

    tallies: dict[str, tuple[int, int]] = {}
    for a in known:
        for tag in set(by_id[a.question_id].misconception_tags):
            wrong, count = tallies.get(tag, (0, 0))
            tallies[tag] = (wrong + (not a.is_correct), count + 1)

    weakest = sorted(
        (TagStat(tag, wrong / count, count) for tag, (wrong, count) in tallies.items() if wrong),
        key=lambda s: (-s.error_rate, -s.count, s.tag),
    )
    return MasteryReport(
        accuracy=sum(a.is_correct for a in known) / total,
        overconfidence_rate=sum(not a.is_correct and a.confidence == "certain" for a in known) / total,
        weakest_tags=weakest,
    )
