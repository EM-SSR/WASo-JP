(set-logic NRA)
(assert (not (forall ((x Real)) (>= (* x x) 0.0))))
(check-sat)
