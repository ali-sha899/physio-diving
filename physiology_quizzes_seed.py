from quiz_models import ConceptualQuizQuestion

PHYSIOLOGY_QUIZ_SEED: list[ConceptualQuizQuestion] = [
    ConceptualQuizQuestion(
        id="cv-mech-01",
        topic_id="cardiovascular",
        subtopic="Venous Return & Cardiac Output Curves",
        difficulty_tier="integrative",
        stem=(
            "A patient develops a large arteriovenous fistula in the thigh while resting supine. "
            "Immediately after opening, which paired shift best describes the new steady-state "
            "intersection of the cardiac function and vascular function curves?"
        ),
        variable_shifts=[
            {"parameter": "TPR", "direction": "down"},
            {"parameter": "Venous Return Curve", "direction": "up"},
        ],
        options=[
            {"id": "A", "text": "Right atrial pressure falls; cardiac output stays unchanged due to baroreflex buffering",
             "why_incorrect_or_correct": "Baroreflexes cannot clamp CO flat when parallel low-resistance flow steepens VR."},
            {"id": "B", "text": "Right atrial pressure rises; cardiac output increases markedly along a steeper venous return slope",
             "why_incorrect_or_correct": "Lowering TPR rotates the VR curve upward/rightward, raising equilibrium CO and RAP."},
            {"id": "C", "text": "Right atrial pressure falls; stroke volume drops from reduced filling time",
             "why_incorrect_or_correct": "High-output shunts typically elevate filling pressure initially."},
            {"id": "D", "text": "Both curves shift left; mean systemic filling pressure must double",
             "why_incorrect_or_correct": "A regional shunt does not automatically double mean systemic filling pressure."},
        ],
        correct_option_id="B",
        mechanism_summary=(
            "An AV fistula creates a low-resistance parallel path, reducing TPR and rotating "
            "the venous return curve clockwise so equilibrium moves to higher CO and higher RAP."
        ),
        misconception_tags=["vr_curve_rotation", "tpr_vs_co_equilibrium"],
        prerequisite_concepts=["Guyton equilibrium", "Mean systemic filling pressure"],
    ),
    ConceptualQuizQuestion(
        id="renal-mech-01",
        topic_id="renal",
        subtopic="Glomerular Hemodynamics",
        difficulty_tier="edge_case",
        stem=(
            "In early diabetes mellitus, afferent arteriolar dilation predominates over efferent tone. "
            "If plasma oncotic pressure stays constant, what happens to filtration fraction (FF = GFR / RPF) "
            "if RPF rises proportionally more than GFR?"
        ),
        variable_shifts=[
            {"parameter": "Afferent Resistance", "direction": "down"},
            {"parameter": "RPF", "direction": "up"},
        ],
        options=[
            {"id": "A", "text": "FF increases because glomerular capillary hydrostatic pressure rises",
             "why_incorrect_or_correct": "Higher PGC helps GFR, but a larger relative RPF jump can lower FF."},
            {"id": "B", "text": "FF decreases even though absolute GFR is elevated",
             "why_incorrect_or_correct": "As a GFR/RPF ratio, a larger percentage rise in RPF than GFR lowers FF."},
            {"id": "C", "text": "FF is unchanged because autoregulation locks GFR/RPF constant",
             "why_incorrect_or_correct": "Autoregulation does not lock the GFR/RPF ratio under hormonal/metabolic shifts."},
            {"id": "D", "text": "FF falls to zero as filtration pressure equilibrium is lost",
             "why_incorrect_or_correct": "Delayed equilibrium generally preserves filtration rather than zeroing it."},
        ],
        correct_option_id="B",
        mechanism_summary=(
            "Separate absolute flux from ratio metrics: hyperfiltration can coexist with a lower "
            "filtration fraction whenever RPF increases by a greater percentage than GFR."
        ),
        misconception_tags=["ratio_vs_flux_renal", "filtration_fraction_dynamics"],
        prerequisite_concepts=["Starling forces in glomerulus", "RPF vs GFR"],
    ),
]
