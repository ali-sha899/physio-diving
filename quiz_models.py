from typing import Literal

from pydantic import BaseModel, Field, model_validator

PhysiologyTopicId = Literal[
    "cardiovascular", "respiratory", "renal", "neurophysiology",
    "endocrine", "acid_base", "autonomic", "exercise_diving",
]
DifficultyTier = Literal["mechanistic", "integrative", "edge_case"]
ConfidenceLevel = Literal["guess", "unsure", "certain"]
ShiftDirection = Literal["up", "down", "unchanged", "biphasic"]
OptionId = Literal["A", "B", "C", "D"]


class VariableShift(BaseModel):
    parameter: str = Field(min_length=1)
    direction: ShiftDirection


class QuizOption(BaseModel):
    id: OptionId
    text: str = Field(min_length=5)
    why_incorrect_or_correct: str = Field(min_length=5)


class ConceptualQuizQuestion(BaseModel):
    id: str = Field(min_length=3)
    topic_id: PhysiologyTopicId
    subtopic: str = Field(min_length=2)
    difficulty_tier: DifficultyTier
    stem: str = Field(min_length=20)
    variable_shifts: list[VariableShift] = Field(default_factory=list)
    options: list[QuizOption] = Field(min_length=4, max_length=4)
    correct_option_id: OptionId
    mechanism_summary: str = Field(min_length=15)
    misconception_tags: list[str] = Field(min_length=1)
    prerequisite_concepts: list[str] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_options(self) -> "ConceptualQuizQuestion":
        if sorted(o.id for o in self.options) != ["A", "B", "C", "D"]:
            raise ValueError("Options must use IDs A, B, C and D exactly once.")
        if len({o.text.strip().casefold() for o in self.options}) != 4:
            raise ValueError("Option texts must be unique.")
        return self


class TopicQuizAttempt(BaseModel):
    question_id: str = Field(min_length=1)
    selected_option_id: OptionId
    confidence: ConfidenceLevel
    is_correct: bool
    time_spent_ms: float = Field(ge=0)
