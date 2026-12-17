steps = 10000
if steps < 10000:
    print("Steps are less than 10000.")
else:
    print("Steps are not less than 10000.")

def assess_day(steps, goal=10000):
    return steps >= goal

def predict_step_goal(steps, goal=10000):
    if steps >= goal:
        return "Goal achieved"
    else:
        return "Goal not achieved"
    