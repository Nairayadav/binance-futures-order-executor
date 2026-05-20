import argparse

from bot.orders import place_order

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:

        validated_side = validate_side(args.side)

        validated_order_type = validate_order_type(args.type)

        validated_quantity = validate_quantity(args.quantity)

        if validated_order_type == "LIMIT" and not args.price:
            raise ValueError(
                "Price is required for LIMIT orders"
            )

        print("\n" + "=" * 40)
        print("ORDER REQUEST")
        print("=" * 40)

        print(f"Symbol      : {args.symbol.upper()}")
        print(f"Side        : {validated_side}")
        print(f"Order Type  : {validated_order_type}")
        print(f"Quantity    : {validated_quantity}")

        if args.price:
            print(f"Price       : {args.price}")

        print("=" * 40)

        order_response = place_order(
            symbol=args.symbol.upper(),
            side=validated_side,
            order_type=validated_order_type,
            quantity=validated_quantity,
            price=args.price
        )

        print("\n" + "=" * 40)
        print("ORDER EXECUTED SUCCESSFULLY")
        print("=" * 40)

        print(f"Full Response : {order_response}")
        
        print(f"Order ID      : {order_response.get('orderId', 'N/A')}")
        print(f"Status        : {order_response.get('status', 'N/A')}")
        print(f"Executed Qty  : {order_response.get('executedQty', 'N/A')}")
        print(f"Average Price : {order_response.get('avgPrice', 'N/A')}")

        print("=" * 40)

    except Exception as error:

        print("\n" + "=" * 40)
        print("ORDER FAILED")
        print("=" * 40)

        print(f"Reason: {str(error)}")

        print("=" * 40)


if __name__ == "__main__":
    main()