def read_file(filename: str) -> list[str]:
    with open(filename) as f:
        return f.readlines()


def create_adjacency_dictionary(input):
    ret_dict = {}
    for line in input:
        part1, part2 = line.split("-")
        vertex = int(part1)
        adjacents = {int(x) for x in part2.strip().split(",")}
        if vertex not in ret_dict:
            ret_dict[vertex] = set()
        ret_dict[vertex].update(adjacents)
        for adjacent in adjacents:
            if adjacent not in ret_dict:
                ret_dict[adjacent] = set()
            ret_dict[adjacent].add(vertex)
    return ret_dict


def find_corners(ret_dict: dict) -> list[int]:
    corners = []
    for key, value in ret_dict.items():
        if len(value) == 2:
            corners.append(key)
    return corners


def find_length(ret_dict: dict) -> int:
    return int(len(ret_dict)**0.5) - 1


def run_search(ret_dict: dict, position: int, length : int, edge_dict, distance = 0) -> dict:
    if distance > length:
        return
    if position in edge_dict and distance >= edge_dict[position]:
        return
    edge_dict[position] = distance
    for edge in ret_dict[position]:
        run_search(ret_dict, edge, length, edge_dict, distance + 1)


def search(ret_dict: dict) -> int:
    corners = find_corners(ret_dict)
    length = find_length(ret_dict)
    list_of_distances_dictionaries = []
    for corner in corners:
        edge_dict = {}
        run_search(ret_dict, corner, length, edge_dict)
        list_of_distances_dictionaries.append(edge_dict)
    for key in list_of_distances_dictionaries[0]:
        if key in list_of_distances_dictionaries[1] and key in list_of_distances_dictionaries[2] and key in list_of_distances_dictionaries[3]:
            return key


def find_coords(ret_dict, to_find, starts):
    length = find_length(ret_dict)
    list_of_distances_dictionaries = []
    for start in starts:
        edge_dict = {}
        run_search(ret_dict, start, length*2, edge_dict)
        list_of_distances_dictionaries.append(edge_dict)
    distances = []
    for dictionary in list_of_distances_dictionaries:
        distances.append(dictionary[to_find])
    d1, d2, d3 = distances
    solutions = []
    for x in range(1, 100):
        for y in range(1, 100):
            if (d1 == abs(x - 47) + abs(y - 30)
                and d2 == abs(x - 29) + abs(y - 59)
                and d3 == abs(x - 56) + abs(y - 35)):
                solutions.append((x, y))
    print(solutions) # There is 15 possible solutions!! Oh no!
    print(len(solutions)) #TBH I just tried all the solutions and found the right one. I am not proud of this but it works. I will try to find a better solution later.


def main():
    filename = "input_6.txt"
    #filename = "input_6_test.txt"
    lines = read_file(filename)
    ad_dict = create_adjacency_dictionary(lines)
    search(ad_dict)
    print(find_coords(ad_dict, 2026, [1, 2, 3]))


if __name__ == "__main__":
    main()