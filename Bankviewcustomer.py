import oracledb as orc
def viewcustomer():
    try:
        co=orc.connect("system/rajat377@localhost/ORCL")
        crobj=co.cursor()
        print("-" * 70)
        crobj.execute("select * from customer where acno=%d" %int(input("Enter Customer Account No: ")))
        record=crobj.fetchone()
        if record!=None:
            print("\tCustomer Account No. :{}".format(record[0]))
            print("\tCustomer Name. :{}".format(record[1]))
            print("\tCustomer Account Balance :{}".format(record[2]))
            print("\tCustomer Account Pin :{}".format(record[3]))
            print("\tCustomer Aadhar Card :{}".format(record[4]))
            print("\tCustomer Pan Card :{}".format(record[5]))
            print("\tCustomer Bank Name :{}".format(record[6]))
        else:
            print("\tCustomer Account No. Doesn't Exist :")
        print("-"*70)
    except orc.DatabaseError as e:
        print("\tProblem in Oracle Database :",e)
    except ValueError:
        print("\tDon't Enter Alnums,str and symbol for Account No.")

def viewcustomers():
    try:
        co=orc.connect("system/rajat377@localhost/ORCL")
        crobj=co.cursor()
        print("=" * 70)
        crobj.execute("select * from customer order by acno")
        cols=crobj.description
        records=crobj.fetchall()
        for col in cols:
            print("\t{}".format(col[0]),end=" ")
        print()
        print("="*70)
        for record in records:
            for val in record:
                print("\t{}".format(val),end=" ")
            print()
        print("-"*70)
    except orc.DatabaseError as e:
        print("\tProblem in Oracle Database :",e)
