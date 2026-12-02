def read_file(filename: str) -> list[str]:
    with open(filename) as f:
        return f.readlines()


def clean_data(data: list[str]) -> list[int]:
    cleaned = []
    for data_point in data:
        cleaned.append(int(data_point))
    return cleaned


def make_dictionary(cleaned: list[int]) -> dict[int: int]:
    dictionary_cleaned = {}
    for item in cleaned:
        if item not in dictionary_cleaned:
            dictionary_cleaned[item] = 0
        dictionary_cleaned[item] += 1
    return dictionary_cleaned


def get_top_three(dictionary_cleaned: dict[int, int]) -> tuple[int, int, int]:
    sort = sorted(dictionary_cleaned, key=dictionary_cleaned.get, reverse=True)
    return sort[-1], sort[-2], sort[-3] #We can change this to 0, 1, 2 index values to solve
    
    
def main():
    filename = "input_1.txt"
    data = read_file(filename)
    cleaned = clean_data(data)
    dictionary_cleaned = make_dictionary(cleaned)
    max1, max2, max3 = get_top_three(dictionary_cleaned)
    print(max1*max2*max3)


if __name__ == "__main__":
    main()