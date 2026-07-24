from backend.broker.broker_interface import BrokerInterface


class AngelOneBroker(BrokerInterface):

    def login(self):
        print("Logging into Angel One...")

    def logout(self):
        print("Logging out...")

    def place_order(self, order):
        print(f"Placing order: {order}")

    def modify_order(self, order_id, order):
        print("Modify order")

    def cancel_order(self, order_id):
        print("Cancel order")

    def get_positions(self):
        print("Get positions")

    def get_holdings(self):
        print("Get holdings")

    def get_funds(self):
        print("Get funds")

    def get_order_book(self):
        print("Get order book")

    def subscribe_market_data(self):
        print("Subscribe market data")