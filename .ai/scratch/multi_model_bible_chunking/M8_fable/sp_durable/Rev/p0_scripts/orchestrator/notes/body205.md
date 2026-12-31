This section covers receipts lines 1-138 (Phase 0) and review receipts lines 1-128.
MEASURED with campaign/_launch_message_check.py d484a9a6a85c, called as the build and gate tools call it (no --lane-model): rc 0 for the waiting L2 and L2O messages of W8, W9 and W10 and for PB W6. Its self-test passes (108 cases). With --lane-model added, the Fable messages are refused, "the message states no model", because Revelation's Fable messages say "Fable" and not a model id. That rule is in the old version too, so it is not a change; Revelation's tools do not pass that option, and model_check.py measures the model after each launch.
The waiting gates refuse while three lanes run; that is the lane cap, not a fault.
IN FLIGHT, unchanged: L2 W7, L2O W7, PB W6. Next body number: 206. Method: the section of 15:54:21Z.
Lesson: no lesson, because routine.
