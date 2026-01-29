import oracledb as orc

def accountclose():
    try:
        co=orc.connect("system/rajat377@127.0.0.1/ORCL")
        crobj=co.cursor()
        print("-"*70)
        acn=int(input("\tEnter Account Number to Close Close Account : "))
        crobj.execute("delete from customer where acno=:1",(acn,))#oracle expects a list
        #or tuple for parameters but here acn inside parentheses is treated as an int so to make
        # tuple we pass a comma after it to make it tuple.
        confirm=input("\tAre You Sure to Delete Account? (yes/no) :")
        if confirm.lower()!="yes":
            print("\tOperation Canceled.")
        elif crobj.rowcount>0:
            co.commit()
            print("\t{} Record Deleted.".format(crobj.rowcount))
        else:
            print("\t{} Number Does Not Exist.".format(acn))
        print("-" * 70)
    except orc.DatabaseError as de:
        print("Problem in oracle : ", de)
    except ValueError:
        print("Don't Alnums,Str and Symbol for Customer Number.")


