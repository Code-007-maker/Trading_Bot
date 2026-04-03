from binance.client import Client
from binance.exceptions import BinanceAPIException
from .logging_config import logger

def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    """
    Places a Futures order (USDT-M) on the Binance Testnet.
    """
    try:
        # Construct the order parameters
        # side: BUY, SELL
        # type: MARKET, LIMIT
        # For LIMIT orders, quantity and price are required.
        # For MARKET orders, quantity is enough.
        # Note: 'timeInForce' is mandatory for LIMIT orders. We'll use GTC (Good Till Cancelled) by default.

        order_params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "recvWindow": 60000  # 60 seconds tolerance for time synchronization
        }

        if order_type.upper() == "LIMIT":
            order_params["price"] = str(price)
            order_params["timeInForce"] = "GTC" # Good Till Cancelled

        logger.info(f"Placing {order_type} {side} order for {symbol} with quantity {quantity}...")
        
        # Place the order
        response = client.futures_create_order(**order_params)

        # Log the response
        logger.info(f"Order successful! Order ID: {response.get('orderId')}, Status: {response.get('status')}")
        
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error placing order: {e.status_code} - {e.code}: {e.message}")
        return {"error": e.message}
    except Exception as e:
        logger.error(f"An unexpected error occurred: {str(e)}")
        return {"error": str(e)}
