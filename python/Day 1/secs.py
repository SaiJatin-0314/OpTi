print("1.Secs to Hrs \n 2.Hrs to secs")
choice=int(input("ENter choice: "))
if choice==1 :
    secs=int(input("ENter seconds: "))
    hrs=float(secs)/3600
    print(f"Hours: {hrs}")
elif choice==2:
    hrs=float(input("ENter hours: "))
    secs=int(hrs*3600)
    print(f"Seconds: {secs}")