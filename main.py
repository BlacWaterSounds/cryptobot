# main.py
import quickfix as fix
from src.engine import TradingApp

def run():
    settings = fix.SessionSettings("config/initiator.cfg")
    app = TradingApp()
    store = fix.FileStoreFactory(settings)
    log = fix.FileLogFactory(settings)
    
    initiator = fix.SocketInitiator(app, store, settings, log)
    initiator.start()
    
    # Keep the process alive
    import time
    while True:
        time.sleep(1)

if __name__ == "__main__":
    run()
