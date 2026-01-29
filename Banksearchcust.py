import oracledb as orc
def searchcustomer():
    try:
        co=orc.connect("system/rajat377@localhost/ORCL")
        cro=co.cursor()
        print("-" * 70)
        cro.execute("select * from customer where acno=%d" % int(input("Enter Customer Account Number :")))
        rec=cro.fetchone()
        if rec!=None:
            print("\t Account Number Found and Valid.")
        else:
            print("\t Account Number Doesn't Exist.")
        print("-"*70)
    except orc.DatabaseError as e:
        print("\tProblem in Oracle :",e)
    except ValueError:
        print("\tDon't Enter Alnums,Str and Symbol for Account Number.")