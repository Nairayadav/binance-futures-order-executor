from bot.logging_config import logger
import random


def place_order(symbol, side, order_type, quantity, price=None):

    try:

        order_params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":

            order_params["price"] = price
            order_params["timeInForce"] = "GTC"

        logger.info(f"Order Request: {order_params}")

        mock_response = {
            "orderId": random.randint(1000000, 9999999),
            "status": "FILLED",
            "executedQty": quantity,
            "avgPrice": price if price else "108500.25",
            "symbol": symbol
        }

        logger.info(f"Order Response: {mock_response}")

        with open("logs/order_history.txt", "a") as file:
            file.write(f"{mock_response}\n")

        return mock_response

    except Exception as error:

        logger.error(f"Order Error: {str(error)}")

        raise