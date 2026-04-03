import argparse
import sys
from bot.client import get_binance_client
from bot.validators import validate_args
from bot.orders import place_futures_order
from bot.logging_config import logger

def main():
    """
    Main entry point for the Binance Futures Testnet CLI bot.
    """
    parser = argparse.ArgumentParser(description="Binance Futures Testnet CLI Ordering Bot")
    
    # Define CLI arguments
    parser.add_argument("--symbol", type=str, required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, choices=["BUY", "SELL", "buy", "sell"], help="Order side (BUY/SELL)")
    parser.add_argument("--type", type=str, required=True, choices=["MARKET", "LIMIT", "market", "limit"], help="Order type (MARKET/LIMIT)")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity (float)")
    parser.add_argument("--price", type=float, help="Order price (required for LIMIT orders)")

    args = parser.parse_args()

    # Step 1: Validate input
    logger.info("Initializing order request...")
    validate_args(args)

    # Step 2: Initialize Binance Client
    try:
        client = get_binance_client()
    except Exception:
        # Error logged in get_binance_client
        sys.exit(1)

    # Step 3: Place order
    logger.info("Placing order...")
    response = place_futures_order(
        client=client,
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )

    # Step 4: Display Order Summary Output
    if "error" in response:
        logger.error(f"Order placement failed: {response.get('error')}")
        sys.exit(1)
    else:
        # Successful response processing
        # Binance order response for Futures includes:
        # orderId, status, executedQty, avgPrice, etc.
        
        # Display summary to user
        print("\n" + "="*50)
        print("           ORDER SUMMARY")
        print("="*50)
        print(f"Symbol:       {response.get('symbol')}")
        print(f"Side:         {response.get('side')}")
        print(f"Type:         {response.get('type')}")
        print(f"Status:       {response.get('status')}")
        print("-" * 50)
        print(f"Order ID:     {response.get('orderId')}")
        print(f"Quantity:     {response.get('origQty')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Average Price: {response.get('avgPrice')}")
        print("="*50)
        print("Success: Order successfully processed on Testnet!\n")

if __name__ == "__main__":
    main()
