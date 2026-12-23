# f is defined where k = 5; g calls it where k = 100
# expect ast: (let k 5 (fun f n (+ n k) (fun g m (let k 100 (call f m)) (call g 1))))
# expect check: OK
# expect static: 6
# expect dynamic: 101
let k = 5 in
let fun f(n) = n + k in
let fun g(m) = let k = 100 in f(m) in
g(1)