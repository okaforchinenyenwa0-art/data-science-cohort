def main():

    target = 2_000_000
    weekly = 450_000
    weeks= weeks_to_target(target, weekly)

    print(f"Nenye hit her target in {weeks} week")

def weeks_to_target(target, weekly):
    saved= 0
    week= 0
    while saved < target:
        week = week+1
        saved += weekly
        print(f"Week{week}:  ${saved:,}")
    return week

    
main()


