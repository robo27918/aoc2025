path ="C:/Users/robto/Python/aoc2025/test1.txt"
def solve(rotation,cur_pos):
    '''
        returns the end positon, given a rotation
        and a starting point (cur_pos)
    '''
    direction,num = rotation[:1], int(rotation[1:])
    print('dir',direction, 'num',num)
    if direction == 'R':
        return (cur_pos + num) % 100
    return(cur_pos - num) % 100




    #if you end up at zero return 
with open(path,'r') as f:
    start = 50
    total = 0
    lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = lines[i].replace("\n", "")
        start = solve(lines[i], start)
        if start == 0:
            total +=1
    print(total)
    