import random

def temperature_sensor():
    temp = None
    while True:
        # If sent a value, use it; otherwise generate a random temperature
        override = yield temp
        if override is not None:
            temp = override
        else:
            temp = random.uniform(70, 105)  # Random temperature between 70 and 105

def get_temp():
    # Get the next temperature from the generator
    global sensor_gen
    return next(sensor_gen)

# Initialize generator
sensor_gen = temperature_sensor()
next(sensor_gen)  # Prime the generator

# Create a lazy iterator that stops if temperature > 100
def sentinel_check():
    global sensor_gen
    temp = next(sensor_gen)
    if temp > 100:
        print(f"Critical temperature reached: {temp:.2f}°F - Stopping stream.")
        return "STOP"
    print(f"Temperature: {temp:.2f}°F")
    return temp

# Use iter(callable, sentinel)
stream = iter(sentinel_check, "STOP")

# Consume the stream (you can inject values using send() externally)
for reading in stream:
    # Optionally override a value manually
    if random.random() < 0.1:  # 10% chance to override
        injected = 95.5
        print(f"Injecting override value: {injected}")
        sensor_gen.send(injected)
