def match_word(words):
    ctr=0
    lst=[]
    for word in words:
        if len(word)>1 and word[0] ==word[-1]:
            ctr+=1
            lst.append(word)
    print("list of words with first and last character same \n",lst )
    return ctr
count=match_word(["mom","racecar","coding","python","1321"])
print("number of words with first and last character same:",count)