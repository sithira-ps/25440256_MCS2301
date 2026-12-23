# ^ is right-associative; % binds like * and /
# expect ast: (+ (* (% 7 3) 2) (^ 2 (^ 3 2)))
# expect check: OK
# expect static: 514
# expect dynamic: 514
7 % 3 * 2 + 2 ^ 3 ^ 2