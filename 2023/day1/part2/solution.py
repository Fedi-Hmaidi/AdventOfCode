import os

def read_input(filename='input.txt'):
    file_path = os.path.join(os.path.dirname(__file__), filename)
    with open(file_path, 'r') as f:
        return f.read().strip().splitlines()

def solve_part1(data):

    dictionary = {
        "one": "1",
        "two": "2",
        "three": "3",
        "four": "4",
        "five": "5",
        "six": "6",
        "seven": "7",
        "eight": "8",
        "nine": "9"
    }
    total_sum = 0

    for line in data:
        digits = []
        
        for i in range(len(line)):
            if line[i].isdigit():
                digits.append(line[i])    
            else:
                for key, value in dictionary.items():
                    if line[i:].startswith(key):
                        digits.append(value)

        if digits:
            val = int(digits[0] + digits[-1])
            total_sum += val

    return total_sum

def main():
    data = read_input()
    
    result1 = solve_part1(data)
    print(result1)

if __name__ == '__main__':
    main()
