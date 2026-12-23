# expect ast: (* (max (+ 1 2) 4) 2)
# expect check: OK
# expect static: 8
# expect dynamic: 8
max(1 + 2, 4) * 2