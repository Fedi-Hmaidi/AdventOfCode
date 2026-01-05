import os

def read_input(filename='input.txt'):
    file_path = os.path.join(os.path.dirname(__file__), filename)
    with open(file_path, 'r') as f:
        return f.read().strip().splitlines()

def solve_part1(data):
    total_sum = 0
    for line in data:
        nums = []
        for char in line:
            if char.isdigit():
                nums.append(char)
        if nums:
            val = int(nums[0] + nums[-1])
            total_sum += val
    return total_sum



def main():
    data = read_input()
    
    result1 = solve_part1(data)
    print(result1)
    

if __name__ == '__main__':
    main()
