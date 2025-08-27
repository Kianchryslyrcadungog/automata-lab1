def automaton1(input_string):
    state = "a"    
    for ch in input_string:
        if state == "a":
            if ch == '1':
                state = "b"
            elif ch == "0":
                state = "a"
        elif state == "b":
            if ch == '0':
                state = ""
            elif ch == "1":
                state = "a"
        elif state == "":
            if ch == '0':
                state = "b"
            elif ch == '1':
                state = ""
    return state == ""


# Automaton 2:
def automaton2(input_string, trace=False):
    transitions = {
        'q0': {'a': 'q1', 'b': 'q2'},
        'q1': {'a': 'q3', 'b': 'q0'},
        'q2': {'a': 'q0', 'b': 'q3'},
        'q3': {'a': 'q2', 'b': 'q1'}
    }
    current_state = 'q0'
    if trace:
        print(f"Start at {current_state}")
    for symbol in input_string:
        current_state = transitions[current_state][symbol]
        if trace:
            print(f"Read '{symbol}' → {current_state}")
    if trace:
        print(f"Final state: {current_state}")
    return current_state == 'q3'


# TESTING BOTH AUTOMATA
print("Automaton 1:")
test1 = ["1011", "10111", "101111", "1100", "1000", "0"]
for t in test1:
    print(f"{t}: {'Accepted' if automaton1(t) else 'Rejected'}")

print("\nAutomaton 2 (states q0-q3):")
test2 = ["aa", "bb", "abaa", "a", "b", "aba"]
for t in test2:
    print(f"{t}: {'Accepted' if automaton2(t) else 'Rejected'}")

