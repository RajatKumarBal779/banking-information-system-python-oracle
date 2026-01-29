import oracledb as orc
import sys
sys.path.append("D:\\ADVANCE  FUNCTION PYTHON(COACHING)\\9ATMproject")
from ATMexcept import DepositError,WithDrawError,InSufficientFundError
def deposit():
    try:
        co=orc.connect("system/rajat377@127.0.0.1/ORCL")
        crobj=co.cursor()
        crobj.execute("select * from customer")
        records=crobj.fetchall()
        print("-"*70)
        acn=int(input("\tEnter Customer Account Number : "))
        res=False
        for record in records:
            if record[0]==acn:
                res=True
                break
        if res:
            damt=float(input("\tEnter Deposit Amount : "))
            if damt<=0:
                raise DepositError
            else:
                balance=record[2]+damt
                crobj.execute("update customer set bal=:1 where acno=:2", (balance,acn))
                co.commit()
                print(f"\tYour Account No:{acn} Credited With INR {damt}")
                print(f"\tNow Your Account Balance After Deposit {balance}")
        else:
            print("\tCustomer Account Number Is Invalid--Try Again")
        print("-"*70)
    except orc.DatabaseError as e:
        print("\tProblem in Database:",e)
    except DepositError:
        print("\tDON'T ENTER ZERO or NEGATIVE VALUES for DEPOSIT.")
    except ValueError:
        print("\tDon't Enter Alnums,Str,Symbol Values for Account Number/Deposit.")

def withdraw():
    try:
        co = orc.connect("system/rajat377@127.0.0.1/ORCL")
        crobj = co.cursor()
        crobj.execute("select * from customer")
        records = crobj.fetchall()
        print("-" * 70)
        acn = int(input("\tEnter Customer Account Number : "))
        pin=int(input("\tEnter PIN Number : "))
        res=False
        for record in records:
            if record[0]==acn and record[3]==pin:
                res=True
                break
        if res:
            wamt=float(input("\tEnter Withdraw Amount : "))
            if wamt<=0:
                raise WithDrawError
            else:
                if wamt+500>record[2]:
                    raise InSufficientFundError
                else:
                    balance=record[2]-wamt
                    crobj.execute("update customer set bal=:1 where acno=:2", (balance,acn))
                    co.commit()
                    print(f"\tYour Account Number {acn} debited with INR {wamt}")
                    print(f"\tNow Your Account Balance After Withdrawl {balance}")
        else:
            print("\tYou Entered Wrong Customer Account Number/Pin No--Try Again.")
        print("-" * 70)
    except orc.DatabaseError as e:
        print("\tProblem in Database:", e)
    except WithDrawError:
        print("\tDON'T ENTER ZERO or -VE VALUES for WITHDRAW.")
    except InSufficientFundError:
        print("\tYOUR ACCOUNT DOES NOT HAVE SUFFICIENT FUND.")
    except ValueError:
        print("\tDon't Enter Alphanumerics,Str and Symbol for Account Number/Withdraw amount.")





