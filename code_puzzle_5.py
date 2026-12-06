def run_code(inputs):
    possible = []
    for i in inputs:
        for j in inputs:
            for k in inputs:
                answer = 0
                answer = run_individual(answer, i)
                answer = run_individual(answer, j)
                answer = run_individual(answer, k)
                if answer not in possible:
                    possible.append(answer)
    return sum(possible)


def run_individual(current: int, input: str) -> int:
    if "*" in input:
        value = current * int(input[1])
    elif "oct" in input:
        value = int(oct(current)[2:])
    elif "->" in input:
        string_current = str(current)
        value = ""
        for char in string_current:
            if char != input[0]:
                value += char
            else:
                value += input[3]
    elif "/" in input:
        value = current / int(input[1])
    elif "bksp" in input:
        string_current = str(current)
        if len(string_current) == 1:
            value = 0
        else:
            value = string_current[:-1]
    else:
       value = str(current) + input
    return int(value)


def run_fixed_point_algorithm(inputs):
    """
    We learned about fixed point algorithms in class and they are so cool
    This could easily be rewritten as a solution to a graph but we will
    """
    set_of_points = {0}
    while True:
        current_set = set_of_points.copy()
        for current in current_set:
            for i in inputs:
                answer = run_individual(current, i)
                if answer <= 9999: #I missed this the first time but this instruction makes it so I don't have a infinite loop
                    set_of_points.add(answer)
        if current_set == set_of_points:
            break
    return sum(set_of_points)


def main():
    inputs = ["*5", "*6", "1", "oct", "0->8", "bksp", "7", "/3", "1->9"]
    test_inputs = ["9", "*9", "/2", "1->9", "oct", "bksp"]
    print(run_code(inputs))
    print(run_fixed_point_algorithm(inputs))


if __name__ == "__main__":
    main()