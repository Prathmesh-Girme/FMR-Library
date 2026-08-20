def filterX(Task, Elements):
    # Task is a function passed in by the caller (higher-order function pattern)
    # e.g. Task = checkeven -> filterX picks only elements where checkeven(no) is True
    result = []

    for no in Elements:
        ret = Task(no)   # call #checkeven(no)

        if(ret == True):
            result.append(no)

    return result


def mapX(Task, Elements):
    # Unlike filterX, we don't check the return value - we just collect it.
    # This means mapX trusts Task to transform every element, not filter them.
    result = []
    for no in Elements:
        ret = Task(no)   # increment value will be returned
        result.append(ret)
    return result


def reduceX(Task, Elements):
    # total acts as the accumulator - it carries the running result across iterations.
    # Note: starting total at 0 works fine for sum-style operations,
    # but would break for something like multiplication (should start at 1 instead).
    # Kept it simple here since this was built for the addition use case,
    # but worth remembering if I extend this to other operations later.
    total = 0
    for no in Elements:
        total = Task(total, no)   # combine accumulator with current element

    return total