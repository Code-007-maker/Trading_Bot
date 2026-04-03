import sys
from .logging_config import logger

def validate_args(args):
    """
    Validates CLI arguments for order placement.
    """
    errors = []

    # Symbol validation
    if not args.symbol:
        errors.append("Error: Symbol (--symbol) is required.")

    # Side validation
    if args.side.upper() not in ["BUY", "SELL"]:
        errors.append(f"Error: Side (--side) must be BUY or SELL. Got: {args.side}")

    # Type validation
    if args.type.upper() not in ["MARKET", "LIMIT"]:
        errors.append(f"Error: Type (--type) must be MARKET or LIMIT. Got: {args.type}")

    # LIMIT order price validation
    if args.type.upper() == "LIMIT" and not args.price:
        errors.append("Error: Price (--price) is required for LIMIT orders.")

    # Quantity validation
    if args.quantity <= 0:
        errors.append(f"Error: Quantity (--quantity) must be greater than zero. Got: {args.quantity}")

    if errors:
        for error in errors:
            logger.error(error)
        sys.exit(1)

    return True
