class MovieBooking:
    def __init__(self):
        self.movie_name = "Pushpa 3"
        self.show_time = "7:00 PM"

        self.seats = {
            "Balcony": 300,
            "Corner": 250,
            "Regular": 200
        }

        self.food_menu = {
            "Popcorn": 120,
            "Coke": 60,
            "Burger": 150,
            "French Fries": 100
        }

    def display_movie_details(self):
        print("\n----- MOVIE DETAILS -----")
        print("Movie Name :", self.movie_name)
        print("Show Time  :", self.show_time)

    def display_seats(self):
        print("\n----- SEATING AREAS -----")
        for seat, price in self.seats.items():
            print(f"{seat} - ₹{price}")

    def display_food_menu(self):
        print("\n----- FOOD MENU -----")
        for item, price in self.food_menu.items():
            print(f"{item} - ₹{price}")

    def book_ticket(self):
        ticket_no = input("\nEnter Ticket Number: ")

        self.display_seats()
        seat_type = input("\nChoose Seat Type: ")

        seat_price = self.seats.get(seat_type, 0)

        self.display_food_menu()
        food_item = input("\nChoose Food Item: ")

        food_price = self.food_menu.get(food_item, 0)

        total = seat_price + food_price

        print("\n===== TICKET SUMMARY =====")
        print("Ticket Number :", ticket_no)
        print("Movie Name    :", self.movie_name)
        print("Show Time     :", self.show_time)
        print("Seat Type     :", seat_type)
        print("Food Item     :", food_item)
        print("Total Amount  : ₹", total)


# Create Object
movie = MovieBooking()

movie.display_movie_details()
movie.book_ticket()