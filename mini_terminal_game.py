print("----------TERMINAL ADVENTURE GAME------------ ")
print("\nChoose how you wanna live Today!")
choice=int(input("\n1.🌅 A Day Before Exam\n2.🏫 Your First Day at College\n3.💼 Internship Chaos Day\n4.Exit Game\n"))

while True:
    if choice==1:
        print("\nTheme: You’re a student preparing for an important exam.")
        choice1=int(input("\n1.Morning\n2.Afternoon\n3.Night\n"))

        if choice1==1:
            choice2=int(input("\n1.Wakeup Early🌞\n2.Snooze Alarm😴\n"))
            if choice2==1:
                print("\nCongrats!,you got whole a Day to spend and Study.🧾\nEnd of the Day!")
            elif choice2==2:
                print("\nOopps! You slept till Night!🥲\nEnd of the Day!\n")
            else:
                print("Invalid input!\n")

        elif choice1==2:
            print("\nyeh!You can study the whole day🧾\nEnd of the Day!")
        elif choice1==3:
            print("\nIt's DO or DIE time..🫡\nEnd of the Day!")
        else:
            print("Invalid input!\n")
        choice=int(input("\n1.🌅 A Day Before Exam\n2.🏫 Your First Day at College\n3.💼 Internship Chaos Day\n4.Exit Game\n"))

        
    elif choice==2:
        print("\nTheme: New environment, social + academic choices.")
        choice3=int(input("\n1.Choose an outfit\n2.Go in regular fit.\n"))

        if choice3==1:
            print("\nYO! You slayed the first impression.💃")
        elif choice3==2:
            print("\nYou look decent like an NPC .🤖")
        else:
            print("Invalid input!\n")

        choice4=int(input("\n1.Sit on the First bench(Like a Nerd)\n2.Sit on the last bench(Back Bencher)\n"))

        if choice4==1:
            print("\nYou made a good impression on teachers!\nEnd of the Day!\n")
        elif choice4==2:
            print("\nYou enjoyed the whole day and made new friends\nEnd of the Day!.")
        else:
            print("Invalid input!\n")
        choice=int(input("\n1.🌅 A Day Before Exam\n2.🏫 Your First Day at College\n3.💼 Internship Chaos Day\n4.Exit Game.\n"))   

        

    elif choice==3:
        print("\nTheme: You’re an intern trying to survive office life.")
        choice5=int(input("\n1.Work all Day sincerely\n2.Just pretend you are doing the work and play games.\n "))

        if choice5==1:
            choice6=int(input("\n1.go grab a coffee\n2.Fast all Day."))
            if choice6==1:
                print("\nYou took that Boosted your Energy⚡(work faster.)\nDay End!")
            elif choice6==2:
                print("\nYou feel weak now(Cannot finish work🥲)\nDay End!\n")
            else:
                print("Invalid input!\n")
           
        elif choice5==2:
            print("\nManager Spot you playing games.(You are in a trouble now!)\n")
            choice7=int(input("\n1.Change the Tab and pretend nothing happened.\n2.Take responsibility for your actions.\n"))
            if choice7==1:
                print("\npsych!,You almost got fired!")
            elif choice7==2:
                print("\nGood decision(HR. is impressed!)")
            else:
                print("Invalid input!\n")
        else:
            print("Invalid input!\n")
        choice=int(input("\n1.🌅 A Day Before Exam\n2.🏫 Your First Day at College\n3.💼 Internship Chaos Day\n4.Exit Game.\n"))   
    elif choice==4:
        print("Game Over!")
        break

    else:
        print("\nInvalid input,Try again.")
        break
