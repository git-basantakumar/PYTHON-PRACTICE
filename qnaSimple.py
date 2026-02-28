questions = ("1. Whis is the PM of India ?", "2. Who is the President of Russia ? ",
             "3. who is the President of Chaina ?", "4. Who is the PM of UAE ?")
optns = (("A. Narendra Modi.", "B. Amit Shah.", "C. Rahul Gandhi.", "D. Yogi Adityanath"),
       ("A. Joseh Stalin", "B. Vladimir Lenin", "C. Vladimir Putin", "D. Nikita Khurshchev"),
       ("A. Mao Zedong", "B. Xi JinPing", "C. Hu Jintao", "D. Den Xiaoping"),
       ("A. Mohammed bin Salman", "B. Sheikh Sultan bin Mohammed Al-Qasimi", "C. Mohammed bin Zayed Al Nahyan",
        "D. Mohammed bin Rashid Al Makhtom")
       )
anslist = ["A", "C", "B", "D"]
q_index = 0
score = 0
print("Try to guess the leaders.... \n\n")
for question in questions:
    print(question,"\n")
    for optn in optns[q_index]:
        print(optn)
    ans = input("\nEnter your answer A/B/C/D: ").upper()
    if ans == anslist[q_index]:
        print(f"You gussed it right..\n")
        score += 1
    else:
        print(f"You gussed it wrong, {anslist[q_index]} is the correct answer..\n")
    q_index += 1
    
score = float(score/len(questions)*100)
print("\nYour success rate is:", score,"%")