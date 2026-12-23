# Division by zero
# expect ast: (let x 0 (/ 10 x))
# expect check: OK
# expect static: RUNTIME ERROR
# expect dynamic: RUNTIME ERROR
let x = 0 in 10 / x