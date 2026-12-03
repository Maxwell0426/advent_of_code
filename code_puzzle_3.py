class Forest:
    def __init__(self, input_filename):
        lines = []
        with open (input_filename) as f:
            lines = f.readlines()
        self.forest = [[char for char in line.strip()] for line in lines]
        self.width = len(self.forest[0])
        self.height = len(self.forest)


    def check_square(self, x, y):
        squares_to_add = 0
        for i in range(1, self.height):
            try:
                if self.forest[y+i][x] == "#" and self.forest[y][x+i] == "#" and self.forest[y+i][x+i] == "#":
                    squares_to_add += 1
            except IndexError:
                continue
        return squares_to_add


    def run_forest_normal(self):
        squares = 0
        for i in range(self.width):
            for j in range(self.height):
                if self.forest[j][i] == "#":
                    squares += self.check_square(i, j)
        return squares


    def check_square_diagonal(self, x, y):
        squares_to_add = 0
        for i in range(1, self.height):
                for j in range(-i, i):
                    try:
                        if (x+j < 0 or y+i < 0 or x+i < 0 or y-j < 0 or x+i+j < 0 or y+i-j < 0):
                            continue
                        if self.forest[y+i][x+j] == "#" and self.forest[y-j][x+i] == "#" and self.forest[y+i-j][x+i+j] == "#":
                            squares_to_add += 1
                    except IndexError:
                        continue
        return squares_to_add


    def run_forest_diagonal(self):
        squares = 0
        for i in range(self.width):
            for j in range(self.height):
                if self.forest[j][i] == "#":
                    squares += self.check_square_diagonal(i, j)
        return squares


if __name__ == "__main__":
    forest = Forest("input_3_test.txt")
    print(forest.run_forest_normal())
    print(forest.run_forest_diagonal())
