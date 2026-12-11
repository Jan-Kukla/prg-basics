import queue

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}" # brackets ok
expression2 = "[(2+3]/4)"                 # brackets not correct
expression3 = "(2-3*4+(5/6)"              # brackets not correct

def brackets_ok(expression):
    czy_prawda = True
    stos = queue.LifoQueue()
    for a in range(len(expression)):
        if expression[a] == "[" or expression[a] == "(" or expression[a] == "{":
            stos.put(expression[a])
        elif expression[a] == "]" or expression[a] == ")" or expression[a] == "}":
            porownanie = stos.get()
            if porownanie == "[" and expression[a] != "]" or porownanie == "{" and expression[a] != "}" or porownanie == "(" and expression[a] != ")":
                czy_prawda = False
                break
    return czy_prawda #True if brackets in expression are ok of False otherwise

if brackets_ok(expression1):
   print(f'expression1 jest ok')
else:
   print(f'expression2 jest nie ok')

if brackets_ok(expression2):
    print(f'expression1 jest nie ok')
else:
    print(f'expression2 jest nie ok')