import quickfix as fix
import logging
from .strategy import TradingStrategy

class TradingApp(fix.Application):
    def __init__(self):
        super().__init__()
        self.strategy = TradingStrategy()
        self.sessionID = None

    def onCreate(self, sessionID): 
        self.sessionID = sessionID
        logging.info(f"Session Created: {sessionID}")

    def onLogon(self, sessionID): 
        logging.info(f"Logon successful: {sessionID}")

    def onLogout(self, sessionID): 
        logging.info(f"Logout: {sessionID}")

    def toAdmin(self, message, sessionID): pass
    def fromAdmin(self, message, sessionID): pass

    def fromApp(self, message, sessionID):
        """Incoming Market Data or Execution Reports go here."""
        # Use MessageCracker here to parse specific FIX types
        logging.info(f"App message received: {message}")

    def toApp(self, message, sessionID): pass

    def place_order(self, symbol, side, qty, price):
        """Constructs and sends a New Order Single (35=D)"""
        message = fix.Message()
        message.getHeader().setField(fix.BeginString("FIX.4.4"))
        message.getHeader().setField(fix.MsgType("D"))
        
        message.setField(fix.Symbol(symbol))
        message.setField(fix.Side(side))
        message.setField(fix.OrderQty(qty))
        message.setField(fix.Price(price))
        message.setField(fix.OrdType("2")) # Limit Order
        
        fix.Session.sendToTarget(message, self.sessionID)
