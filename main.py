total_fee=45000
paid_fee=int(input("enter paid fee: "))
total_classes=12
allowed_classes=(75/100)*12
attended_classes=int(input("enter classes attended: "))
if paid_fee >=total_fee:
    if attended_classes >= allowed_classes:
        print("you ae eligible for the exam")
    else:
        print("less class attended, not eligible")
else:    
    print("school fees not complete, not eligible")


