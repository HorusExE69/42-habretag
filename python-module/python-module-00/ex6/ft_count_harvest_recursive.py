def count_days(day: int, days: int) -> None:
    if day > days:
        print("Harvest time!")
        return
    print(f"Day {day}")
    count_days(day + 1, days)


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    count_days(1, days)
