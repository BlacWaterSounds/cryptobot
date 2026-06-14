import logging

class TradingStrategy:
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def on_market_data(self, symbol, bid, ask):
        """
        Add your logic here: 
        e.g., if ask < moving_average: return 'BUY'
        """
        self.logger.info(f"Market update for {symbol}: Bid={bid}, Ask={ask}")
        # Logic to return a signal to the engine
        return None

    def calculate_position_size(self, balance):
        # Implementation of your risk management rules
        return 0.1 # Example: 0.1 BTC
