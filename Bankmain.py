from Bankmenu import menu
from BankAccountopen import openaccount
from Bankpin import pingenerate,pinupdate
from Bankdepo import deposit,withdraw
from Bankcloseaccount import accountclose
from Bankviewcustomer import viewcustomer,viewcustomers
from Banksearchcust import searchcustomer
while True:
    try:
        menu()
        choice=int(input("Enter your choice :"))
        match choice:
            case 1:
                openaccount()
            case 2:
                pingenerate()
            case 3:
                pinupdate()
            case 4:
                deposit()
            case 5:
                withdraw()
            case 6:
                searchcustomer()
            case 7:
                viewcustomer()
            case 8:
                viewcustomers()
            case 9:
                accountclose()
            case 10:
                print("\tThanks For Using This Project.")
                break
            case _:
                print("\tYour Choice Of Selection Is Wrong--Try Again.")
    except ValueError:
        print("\tDon't Enter Alnums,Str And Symbol For Choice.")
