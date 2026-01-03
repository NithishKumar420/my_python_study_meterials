# NESTED CONDITIONAL STATEMENTS


# YOU  CAN PLACE ONE MORE {if,elif, (OR) else} STATEMENTS
#INSIDE ANOTHER {if,elif,(OR) else} STATEMENTS TO CRATE NESTED CONDITIONS STATEMENTS 


# FIND THE NUMBER IS EVEN OR ODD AND ALSO POSITIVE AND NEGATIVE

num = int(input("enter a number"))

if num >= 0:

    print("the number is positive")

    if num % 2 == 0:

        print("the number is even")

    else:

        print("the number is odd")


else:

    print("the number is negative")

