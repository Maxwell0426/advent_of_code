def run_instructions(instructions: str, pattern: str) -> int:
    distance = 0
    sequence = (pattern * len(instructions))[1:]
    for instruction in instructions:
        to_add = 0
        while sequence:
            if sequence[0] != instruction:
                to_add += 1
                sequence = sequence[1:]
            else:
                to_add += 1
                sequence = sequence[1:]
                break
        distance += to_add
    return distance

        
def sort_instructions(instructions: str) -> str:
    counts = {"r":0, "v":0, "b":0, "g":0, "y":0, "o":0}
    for instruction in instructions:
        counts[instruction] += 1
    new_instructions = ""
    for key, value in counts.items():
        new_instructions += key*value
    return new_instructions
        

def main():
    instructions = "googgrgorgvogbbgvgrgbogrvrbgogrgbvgovorbggogrvgvorogroogrorggovvbrggobogogoorovorgoovoooorvgvgbbovggbgrrggorgvorrbrvogrbgbrrobvvggbogoggrbgooggbvrborgvogbbobboogooororrggoobbrooogovggbgovgooobooggobrvobgoovvgbogboovvggogoggboobggobrobgrroobovrbvborbogovvroogbggvbbbggovobgbbrrvrbvvoovbgbgbggobvbbgggbrgogoroooooovrrgbrobggvroggbggorogbrgrogooroggbvorgggbvvorggoboooboogrvggggbovogvvbggrgovgggggvrrgoovgrrrbvvrggovgggoggbobborgvvgogrgoogogroovgggrgggoorgvogrgovgoggrggrgvooggoovobbgbbvvovgvbgbrovorogvobbborgogggrborbbvgbbvvgoovggvgbrgobbrbogbobbrvgrgvrovvvbbvvgvgboooggvrrvggogbogbgrooogoobvrbovgggbgvbvvgoovrggorgggvooggoovbgoobrbovrgobgbbrvgovrgbogobgobrrvvgvrvrboroobbrvvgrovobbgoogbrrggbggbgrbrbobggvovbgggovvgvoooggvobvgbvgrgbgbgboogobogggrobgovgovgvorogggrrbroggogrgrobrggovoggorrrbrgrgggbovvgvbroggrvgogoboogoogbvbobobbgborgggvbgoogbvgbgobvroovogobovgbvrbbbbrbgogggbbvvrgbrooovbvbbrggrobvgorogvgrgobogbrvggrrbrvbggbvoggvgrrrobb"
    pattern = "roygbv"
    print(run_instructions(instructions, pattern))
    # instructions = "groovyyoyo"
    # pattern = "roygbv"
    instructions = sort_instructions(instructions)
    print(run_instructions(instructions, pattern))
    

if __name__ == "__main__":
    main()