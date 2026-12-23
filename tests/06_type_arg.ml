# A boolean passed to an int function
# expect ast: (fun f x (+ x 1) (call f true))
# expect check: TYPE ERROR
let fun f(x) = x + 1 in f(true)