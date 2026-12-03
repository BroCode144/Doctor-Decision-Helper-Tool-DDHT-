# Mutation testing after new tests: Parth

**File:** app/modules/booking/intake_engine.py
**New tests:** new_tests/test_mutation_parth_A.py (238 cases), new_tests/test_mutation_parth_C.py (1,077 cases, data in mutation_parth_C_data.json). All pass on the unmutated code.
**Method:** survivors of the first run in the functions covered (_answer_target, _said, _negated, _about_others, _denied, _resolved, _norm, rule_patch, _set, _vital, score_device, evidenced, guard) were re-run against the new tests, switching the active mutant in-process with mutmut's set_mutant_under_test.

| | Mutants | Killed | Survived / no tests | Score |
|---|---|---|---|---|
| First run (2,259 of 3,759 mutants generated were run) | 2,169 scored | 1,151 | 1,018 | 53.1% |
| Re-checked survivors (groups A and C) | 450 | 393 | 57 | |
| **After new tests** | 2,169 | 1544 | 625 | **71.2%** |

Survivors in the other functions (_sync_history, save, _ai_turn, turn, fixed_question, missing_fields, _schema_line, chips_for, _sentence and others, 568 mutants) were not re-checked before the deadline and still count as survived.

Remaining survivors in the re-checked groups:
- x__answer_target__mutmut_117
- x__answer_target__mutmut_135
- x__answer_target__mutmut_136
- x__answer_target__mutmut_14
- x__answer_target__mutmut_26
- x__answer_target__mutmut_38
- x__answer_target__mutmut_96
- x__negated__mutmut_17
- x__norm__mutmut_11
- x__vital__mutmut_57
- x__vital__mutmut_58
- x__vital__mutmut_69
- x__vital__mutmut_70
- x__vital__mutmut_88
- x_evidenced__mutmut_14
- x_evidenced__mutmut_19
- x_evidenced__mutmut_25
- x_evidenced__mutmut_28
- x_evidenced__mutmut_29
- x_evidenced__mutmut_33
- x_evidenced__mutmut_37
- x_evidenced__mutmut_5
- x_evidenced__mutmut_51
- x_guard__mutmut_1
- x_guard__mutmut_7
- x_rule_patch__mutmut_104
- x_rule_patch__mutmut_107
- x_rule_patch__mutmut_108
- x_rule_patch__mutmut_143
- x_rule_patch__mutmut_144
- x_rule_patch__mutmut_161
- x_rule_patch__mutmut_168
- x_rule_patch__mutmut_252
- x_rule_patch__mutmut_253
- x_rule_patch__mutmut_260
- x_rule_patch__mutmut_262
- x_rule_patch__mutmut_275
- x_rule_patch__mutmut_289
- x_rule_patch__mutmut_45
- x_rule_patch__mutmut_46
- x_rule_patch__mutmut_55
- x_rule_patch__mutmut_56
- x_rule_patch__mutmut_58
- x_rule_patch__mutmut_59
- x_rule_patch__mutmut_61
- x_rule_patch__mutmut_62
- x_rule_patch__mutmut_70
- x_rule_patch__mutmut_73
- x_rule_patch__mutmut_91
- x_rule_patch__mutmut_92
- x_score_device__mutmut_23
- x_score_device__mutmut_3
- x_score_device__mutmut_35
- x_score_device__mutmut_37
- x_score_device__mutmut_4
- x_score_device__mutmut_44
- x_score_device__mutmut_46
