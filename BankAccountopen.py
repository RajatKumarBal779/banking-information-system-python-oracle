import oracledb as orc
import sys
sys.path.append("D:\\ADVANCE  FUNCTION PYTHON(COACHING)\\8 custom Exceptions and raise keyword")
from nameexcept import ZeroNameLengthError,SpaceError,InvalidNameError
from namevalidation import validate
def openaccount():
    try:
        co = orc.connect("system/rajat377@localhost/ORCL")
        crobj = co.cursor()
        que = """create table customer(
                    ACNO number(4) primary key,
                    CNAME varchar2(15) not null,
                    BAL number(9,2) default 500.00 not null,
                    PIN number(6),
                    AADHARCARD varchar2(12) not null,
                    PANCARD varchar2(15) not null,
                    BNAME varchar2(10) not null
                )"""
        try:
            crobj.execute(que)
        except orc.DatabaseError:
            pass  # Table already exists

        print("-" * 70)
        while True:
            acno = int(input("\tEnter Customer Account Number : "))
            cname = input("\tEnter Customer Name : ")
            cn = validate(cname)
            aadhar = input("\tEnter AADHAR Number : ")
            pan = input("\tEnter PAN Number : ")
            bank = input("\tEnter Bank Name : ")
            b = validate(bank)

            # INSERT with default BAL and NULL PIN
            crobj.execute("""
                insert into customer (ACNO, CNAME, BAL, PIN, AADHARCARD, PANCARD, BNAME)
                values (:1, :2, :3, :4, :5, :6, :7) 
            """, (acno, cn, 500.00, None, aadhar, pan, b))

            co.commit()
            print("\tAccount Created Successfully.")
            print("-" * 70)
            ch = input("\tDo You Want To Enter Another Customer Account Details? (Yes/No) : ")
            if ch.lower() == "no":
                break

    except orc.DatabaseError as de:
        print("\tProblem in Oracle :", de)
    except ValueError:
        print("\tDon't Enter Alphanumeric,Str and Symbol for Account Number.")
    except ZeroNameLengthError:
        print("\tPlease Enter Your Name/Bank Name.")
    except SpaceError:
        print("\tDon't Enter Space For Your Name/Bank Name.")
    except InvalidNameError:
        print("\tInvalid Name/Bank Name--Try Again.")




