import oracledb as orc
def pingenerate():
    try:
        co = orc.connect("system/rajat377@localhost/ORCL")
        crobj = co.cursor()
        crobj.execute("select * from customer")
        records =crobj.fetchall()
        print("-"*70)
        acno=int(input("\tEnter Your Account No. :"))
        res=False
        for record in records:
            if record[0]==acno and record[3]==None :
                res=True
                break
        if res:
            pin=input("\tEnter PIN Number(PIN Number Must Be 6 digits) :")
            if pin.isdigit() and len(pin)==6:
                pin=int(pin)
                crobj.execute("update customer set pin=:1 where acno=:2",(pin,acno))
                co.commit()
                print("\tPIN Generated Successfully.")
            else:
                print("\tDon't Enter Alphabets and Symbol For Pin (Pin Must Be 6 Digits).")
        else:
            print("\tEither Customer Account Number In-Valid or Pin Number Already Generated.")
        print("-"*70)
    except orc.DatabaseError as d:
        print("\tProblem in Oracle :",d)
    except ValueError:
        print("\tDon't Enter Alphanumeric,Str and Symbol for Account Number/Pin.")

def pinupdate():
    try:
        co = orc.connect("system/rajat377@localhost/ORCL")
        crobj = co.cursor()
        crobj.execute("select * from customer")
        records =crobj.fetchall()
        print("-"*70)
        acno=int(input("\tEnter Your Account No. :"))
        res=False
        for record in records:
            if record[0]==acno and record[3]!=None:
                res=True
                break
        if res:
            updatepin=input("\tEnter PIN Number(PIN Number Must Be 6 digits) :")
            if updatepin.isdigit() and len(updatepin)==6 and int(updatepin)!=record[3]:
                updatepin=int(updatepin)
                crobj.execute("update customer set pin=:1 where acno=:2",(updatepin,acno))
                co.commit()
                print("\tPIN Updated Successfully.")
            else:
                print("\tDon't Enter Alphabets,Symbol For Update Pin And Don't Enter Old Pin As New Pin (Pin Must Be 6 Digits) .")
        else:
            print("\tEither Customer Account Number In-Valid or Pin Number Not Generated.")
        print("-" * 70)
    except orc.DatabaseError as d:
        print("\tProblem in Oracle :",d)
    except ValueError:
        print("\tDon't Enter Alphanumeric,Str and Symbol for Account Number/Pin.")
