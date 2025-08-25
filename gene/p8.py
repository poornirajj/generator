def order_processor(orders):
    processed = 0
    total = len(orders)
    for i, order in enumerate(orders, 1):
        pause = yield order  # yield next order
        if pause:
            print(f"Paused at order {i}: {order}")
            while True:
                resume = yield
                if resume:
                    print(f"Resuming from order {i}: {order}")
                    break
        processed += 1
    return f"All {processed} orders processed."

# Usage
orders = ["Order1", "Order2", "Order3", "Order4"]
processor = order_processor(orders)

print(next(processor))         # Start, get first order

print(processor.send(False))   # Process second order without pause

print(processor.send(True))    # Pause after third order

print(processor.send(True))    # Resume processing third order

try:
    while True:
        print(next(processor))
except StopIteration as e:
    print("\nSummary:", e.value)
