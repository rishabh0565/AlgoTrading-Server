from abc import ABC, abstractmethod


class BrokerInterface(ABC):

    @abstractmethod
    def login(self):
        """Authenticate with broker"""
        pass

    @abstractmethod
    def logout(self):
        """Logout from broker"""
        pass

    @abstractmethod
    def place_order(self, order):
        """Place an order"""
        pass

    @abstractmethod
    def modify_order(self, order_id, order):
        """Modify an existing order"""
        pass

    @abstractmethod
    def cancel_order(self, order_id):
        """Cancel an order"""
        pass

    @abstractmethod
    def get_positions(self):
        """Fetch current positions"""
        pass

    @abstractmethod
    def get_holdings(self):
        """Fetch holdings"""
        pass

    @abstractmethod
    def get_funds(self):
        """Fetch available funds"""
        pass

    @abstractmethod
    def get_order_book(self):
        """Fetch order book"""
        pass

    @abstractmethod
    def subscribe_market_data(self):
        """Subscribe to live market data"""
        pass