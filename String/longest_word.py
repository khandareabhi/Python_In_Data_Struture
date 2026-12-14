s ="hello every one one" # string this 
words=s.split()
result=" "

for word in words:
    if len(word)>len(result):
        result=word
        



print("longest words in this : ",result) # print he longest word in that
