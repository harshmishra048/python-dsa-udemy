train_seat = input("enter the seat type you want to book : ").lower()

match train_seat:
    case 'general':
        print(f"your {train_seat} seat is confirmed successfully")
    case 'sleeper':
        print(f"your {train_seat} seat is confirmed successfully")
    case 'ac':
        print(f"your {train_seat} seat is confirmed successfully")
    case 'luxury':
        print(f"your {train_seat} seat is confirmed successfully")
    case _:
        print("invalid seat type")
        
