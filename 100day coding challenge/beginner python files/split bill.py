def split_bill(people): # we are defining split bill so it will calculate all the amount and fair share on the distribution
    total_expenses = sum(people.values())
    fair_share =total_expenses / len(people)

    #we are creating debitors and creditors to store the balance amount so we can calculate how much is owed or how much one must send the amount to another or are they even
    creditors ={} # if the users in balance dictionary are in positve that means they spent the amount more than fair share so they will be owed money by others
    debitors = {} # if the users are in negitive that means they are below fair share and they will to share the amount to their friends

    balance = {} # what balance does is it will calculate the fair share with the input amount of the users
    for name, cost in people.items():
        balance[name] = cost -fair_share
        if balance[name] >0:
            creditors[name] = balance[name]
        elif balance[name] <0:
            debitors[name] = balance[name]

    if creditors and debitors: # here we are checking if the balance directory is having and user input whitout any input it wont run
        for debtor, debt_amount in debitors.items():
            for creditor, creditor_amount in creditors.items():
                if debt_amount <0 and creditor_amount >0:
                    settlement = min(-debt_amount, creditor_amount) # this formula converts the negitve to poitive number and selects the minmum value of the amount to not over pay or underpay
                    print(f"{debtor.title()} pays {settlement:.2f} rupees to {creditor.title()}")
                    debitors[debtor] += settlement
                    creditors[creditor] -= settlement

def main(): # this if for intro
    print("="*50)
    print("WELCOME TO SPLITT BILL CALCULATOR ")
    print("="*50)


main()
#  this is the base code for accepting the users response and lopping them until all your friends has added their expenses.
people = {} # here we are creating a empty dictionary to store the users name and amount they spent.
continous_people = True
while continous_people: # we used the loop here to accept n number of user responses and their costs this loop runs until the condition is no
    name= input("what is your name?\n").lower().strip()
    cost = int(input("what the total amount spend by you in rupees?\n"))
    people[name]=cost
    continue_adding = input("Is there any one else to add their spent expenses? Type 'Yes' or 'No'\n ").lower()
    if continue_adding == "no":
        continous_people = False

split_bill(people)