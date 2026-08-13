print('Hello world!')
print('What is your name?')
name=input('>')
print('Well met, '+name)
if len(name)<5:
    print('Wow, only '+str(len(name))+' character(s) long huh.')
else :
    print('What a long name...'+str( len(name) )+' characters long.')
print('What is your age?')
age=input('>')
print(name+' is currently '+age+', getting old man, time to lock in...')
print(str(int(age)+1)+' might be the end of you...you never know...')

#sample comment