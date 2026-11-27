import math

def f(tree_circumstance):
    promien = tree_circumstance / (2 * math.pi)
    srednica = promien * 2
    if srednica >= 50:
        return True
    else:
        return False

#if __name__ == "__main__":
#    print(f(100))