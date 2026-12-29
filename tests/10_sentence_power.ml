# expect ast: (- (- (^ 2 (^ 3 2)) 4) (* 1 6))
# expect check: OK
# expect static: 502
# expect dynamic: 502
2 ^ 3 ^ 2 - 4 - 1 * 6