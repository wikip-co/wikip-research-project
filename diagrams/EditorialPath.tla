---------------------- MODULE EditorialPath ----------------------
VARIABLES stage, editorApproved, checked
vars == <<stage, editorApproved, checked>>
Init == /\ stage = "start" /\ editorApproved \in BOOLEAN /\ checked = FALSE
Gate == /\ stage = "start"
        /\ stage' = IF editorApproved THEN "yes" ELSE "no"
        /\ UNCHANGED <<editorApproved, checked>>
Work == /\ stage = "yes" /\ stage' = "work"
        /\ UNCHANGED <<editorApproved, checked>>
Check == /\ stage = "work" /\ stage' = "check"
         /\ checked' \in BOOLEAN /\ UNCHANGED editorApproved
Finish == /\ stage = "check"
          /\ stage' = IF checked THEN "done" ELSE "failed"
          /\ UNCHANGED <<editorApproved, checked>>
Stop == /\ stage \in {"done", "no", "failed"} /\ UNCHANGED vars
Revise == /\ stage = "work" /\ stage' = "start"
        /\ checked' = FALSE /\ editorApproved' \in BOOLEAN
Next == Revise \/ Gate \/ Work \/ Check \/ Finish \/ Stop
Prerequisite == stage \in {"yes", "work", "check", "done"} => editorApproved
Completion == stage = "done" => (editorApproved /\ checked)
NoFalseSuccess == stage = "failed" => ~checked
========================================================================
