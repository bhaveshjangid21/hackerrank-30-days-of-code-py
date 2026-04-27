# Enter your code here. Read input from STDIN. Print output to STDOUT
t = int(input())

for i in range(t):
    s = input()
    
    even_char = ''
    odd_char = ''
    
    for x in range(len(s)):
        if x % 2 == 0:
            even_char += s[x]
        else:
            odd_char += s[x]
            
    print(f'{even_char} {odd_char}')
