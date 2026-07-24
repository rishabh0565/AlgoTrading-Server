from backend.config.settings import settings
from backend.broker.angelone_broker import AngelOneBroker; 

def main():

    print("=" * 60)
    print("ALGO TRADING PLATFORM")
    print("=" * 60)

    print(f"Mode           : {settings.app_mode}")
    print(f"Database       : {settings.database_url}")
    print(f"Client Code    : {settings.client_code}")
    print(f"API Key Exists : {settings.smart_api_key is not None}")


    broker = AngelOneBroker(); 
    broker.get_funds()
    broker.login()


if __name__ == "__main__":
    main()