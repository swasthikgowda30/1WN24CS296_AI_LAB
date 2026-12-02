from itertools import product
def pl_true(sentence, model):
    """PL-TRUE?: evaluate a sentence in a (complete) model."""
    if isinstance(sentence, str):
        return model[sentence]
    op, *args = sentence
    if op == "not": return not pl_true(args[0], model)
    if op == "and": return pl_true(args[0], model) and pl_true(args[1], model)
    if op == "or":  return pl_true(args[0], model) or pl_true(args[1], model)
    if op == "=>":  return (not pl_true(args[0], model)) or pl_true(args[1], model)
    if op == "<=>": return pl_true(args[0], model) == pl_true(args[1], model)
    raise ValueError(f"Unknown operator {op}")

def get_symbols(sentence):
    if isinstance(sentence, str):
        return {sentence}
    return set().union(*(get_symbols(arg) for arg in sentence[1:]))

def tt_entails(kb, alpha):
    symbols = sorted(get_symbols(kb) | get_symbols(alpha))
    return tt_check_all(kb, alpha, symbols, {})

def tt_check_all(kb, alpha, symbols, model):
    if not symbols:                                   # EMPTY?(symbols)
        if pl_true(kb, model):
            return pl_true(alpha, model)
        return True                                   # KB false -> always true
    p, rest = symbols[0], symbols[1:]                 # FIRST / REST
    return (tt_check_all(kb, alpha, rest, {**model, p: True}) and
            tt_check_all(kb, alpha, rest, {**model, p: False}))

# ---- Example: Wumpus world (AIMA) ----
KB = ("and",
      ("and",
       ("and", ("not", "P11"), ("<=>", "B11", ("or", "P12", "P21"))),
       ("<=>", "B21", ("or", ("or", "P11", "P22"), "P31"))),
      ("and", ("not", "B11"), "B21"))

queries = {
    "not P12":     ("not", "P12"),
    "not P21":     ("not", "P21"),
    "P12":         "P12",
    "P22":         "P22",
    "P22 or P31":  ("or", "P22", "P31"),
}
for name, alpha in queries.items():
    print(f"KB entails ({name})? {tt_entails(KB, alpha)}")

def truth_table(kb, alpha):
    symbols = sorted(get_symbols(kb) | get_symbols(alpha))
    print(" | ".join(f"{s:>4}" for s in symbols) + " |   KB | alpha")
    entails = True
    for values in product([True, False], repeat=len(symbols)):
        model = dict(zip(symbols, values))
        k, a = pl_true(kb, model), pl_true(alpha, model)
        if k and not a:
            entails = False
        print(" | ".join(f"{str(v)[0]:>4}" for v in values) + f" | {str(k)[0]:>4} | {str(a)[0]:>4}")
    print("KB entails alpha?", entails)

truth_table(KB, ("not", "P12"))