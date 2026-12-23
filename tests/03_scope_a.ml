# expect ast: (let x 2 (fun addX n (+ n x) (let x 10 (call addX 3))))
# expect check: OK
# expect static: 5
# expect dynamic: 13
let x = 2 in
let fun addX(n) = n + x in
let x = 10 in
addX(3)