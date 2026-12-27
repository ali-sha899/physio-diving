from streamlit.testing.v1 import AppTest


def app():
    from components.quiz_ui import render_topic_quiz_runner
    from physiology_quizzes_seed import PHYSIOLOGY_QUIZ_SEED

    render_topic_quiz_runner(PHYSIOLOGY_QUIZ_SEED, "cardiovascular")


def click(at, label):
    next(b for b in at.button if b.label == label).click()
    at.run()
    assert not at.exception


def test_wrong_certain_then_drill():
    at = AppTest.from_function(app).run()
    assert at.radio[0].value is None
    at.radio[0].set_value("A")
    at.button_group[0].set_value("certain")
    at.run()
    click(at, "Submit Answer")
    assert at.error and at.radio[0].value == "A" and at.radio[0].disabled
    click(at, "Flag for Review")
    assert at.radio[0].value == "A"
    click(at, "See Results")
    assert {m.label: m.value for m in at.metric}["Overconfidence rate"] == "100%"
    click(at, "Drill Weakest Tag")
    assert at.radio[0].value is None and not at.error
