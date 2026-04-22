import logging
from binance.exceptions import BinanceAPIException

def place_order(client, symbol, side, order_type, quantity, price=None, stop_price=None):
    try:
        logging.info(f"{symbol} | {side} | {order_type} | qty={quantity} | price={price} | stop={stop_price}")

        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        elif order_type == "STOP":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )

        logging.info(f"Response: {response}")
        return response

    except BinanceAPIException as e:
        logging.error(f"Binance error: {e}")
        raise
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        raise