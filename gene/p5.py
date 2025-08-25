def email_batch_sender(emails):
    index = 0
    batch_size = 1
    failures = []
    total_sent = 0

    try:
        while index < len(emails):
            try:
                for _ in range(batch_size):
                    if index >= len(emails):
                        break
                    email = emails[index]
                    index += 1
                    yield email  # yield one email
                    total_sent += 1
            except Exception as e:
                print(f"[Error] Failed to send email at index {index - 1}: {e}")
                failures.append(emails[index - 1])
            # Wait for new batch size via .send()
            new_batch = yield
            if isinstance(new_batch, int):
                batch_size = new_batch
    finally:
        return {
            "total_sent": total_sent,
            "failures": failures,
            "remaining": len(emails) - index
        }

# -- Usage Example --

emails = ["a@example.com", "b@example.com", "c@example.com", "d@example.com"]
gen = email_batch_sender(emails)
next(gen)  # Prime the generator

try:
    while True:
        email = gen.send(None)
        print(f"Sending to: {email}")
        
        # Simulate a dynamic batch size change
        if email == "b@example.com":
            gen.send(2)  # increase batch size

        # Simulate a failure
        if email == "c@example.com":
            gen.throw(Exception("Simulated Failure"))

except StopIteration as e:
    print("\n[Batch Summary]")
    print(e.value)
