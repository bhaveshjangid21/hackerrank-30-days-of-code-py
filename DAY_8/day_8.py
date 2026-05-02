# Enter your code here. Read input from STDIN. Print output to STDOUT
import sys

n = int(input())

phone_book = {}


for _ in range(n):
    entry  = input().split()
    name = entry[0]
    number = entry[1]
    phone_book[name] = number
    
    
queries = sys.stdin.read().split()

for name in queries:
    if name in phone_book:
        print(f'{name}={phone_book[name]}')
    else:
        print('Not found')
        
 