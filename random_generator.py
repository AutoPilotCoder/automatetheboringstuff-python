import random, sys
print('Pick a number lil bro.')
num=input('>')
count=0
while True:
    try:
        count+=1
        rand=random.randint(1,int(num))
        print(str(rand)+'!')
        if int(rand) == int(num):
            print('DING DING DING WE HAVE A WINNER!!')
            print('That was '+str(count)+' rolls!')
            if int(count)>100:
                print('Hey man nobody forced you to pick a number this big.')
            sys.exit()
        print('Rerolling...')
    except Exception:
        print('You know what a number is?')
        sys.exit()