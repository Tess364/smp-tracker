steps = 10000
if steps < 10000:
    print("Steps are less than 10000.")
else:
    print("Steps are not less than 10000.")

<<<<<<< HEAD
def assess_day(steps):
    return steps >= 10000
=======

def assess_day(steps,goal=10000):
    return steps >= goal
>>>>>>> feature/flexible-goal
