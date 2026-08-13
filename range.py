print('Choose starting number')
start=input('>')
print('Choose ending number')
while True:
    end=input('>')
    if int(start)>int(end):
        print('Are you for real right now?')
    else:
        print('What about steppies?')
        step_input=input('>')
        try:
            step=int(step_input)
            print('Okay then, '+str(int(step))+' steppies selected.')
        except:
            step=1
            print("I'm just going to ignore whatever the hell that is.")
            
            
        for i in range(int(start),int(end)+1,int(step)):
            print('Currently at number '+str(i))
        break