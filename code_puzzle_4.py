def read_file(filename: str) -> list[str]:
    with open(filename) as f:
        return f.readlines()


def run_counts(data: list[str]) -> int:
    """
    Okay here is my idea find out what values are in the code with a counting dictionary
    if the number is zero add 1, if the number is 1 add 1. After that we need a good
    pattern matching system. Maybe instead of a counting dictionary we use a placement
    where the value is a list with each position of the item. ? don't get positions
    """
    counts = 0
    for input in data:
        counts += find_best_count(input)
    return counts


def find_best_count(input: str) -> int:
    position_dictionary = {}
    for i, char in enumerate(input):
        if char != "?":
            if char not in position_dictionary:
                position_dictionary[char] = []
            position_dictionary[char].append(i)
    if len(position_dictionary) <= 1:
        return 1
    else:
        for length in range(1, len(input)+1):
            pattern = ["?"]*length
            valid = True
            for key, positions in position_dictionary.items():
                for position in positions:
                    trial = position % length
                    if pattern[trial] == "?":
                        pattern[trial] = key
                    if pattern[trial] != key:
                        valid = False
                        break
                if not valid:
                    break
            if valid:
                return length
            

def combiner(input: list[str]) -> str:
    combined = ""
    for item in input:
        combined += item
    return combined


def main():
    input_file = "input_4.txt"
    lines = read_file(input_file)
    cleaned = [line.strip() for line in lines]
    counts = run_counts(cleaned)
    print(counts)
    combined = combiner(cleaned)
    count_2 = find_best_count(combined)
    print(count_2)


if __name__ == "__main__":
    main()