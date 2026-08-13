count=0
while True:
    count+=1
    if count%5==0:
        print('Are you like...stupid or something?')
    print('Please type your name')
    name=input('>')
    if name=='your name':
        break
print('Thanks for following basic instructions, good boy/girl.')
print('That took '+str(count)+' tries.')