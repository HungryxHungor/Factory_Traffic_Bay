from collections import defaultdict

processed_events = set()
vehicle_queues = defaultdict(int)


def process_event(event):
    event_id = event["event_id"]

    if event_id in processed_events:
        return {"status": "duplicate"}

    direction = event["direction"]

    if event["event_type"] == "VEHICLE_ARRIVED":
        vehicle_queues[direction] += 1

    elif event["event_type"] == "VEHICLE_CLEARED":
        if vehicle_queues[direction] <= 0:
            raise ValueError("Queue cannot be negative")

        vehicle_queues[direction] -= 1

    else:
        raise ValueError("Invalid event type")

    processed_events.add(event_id)

    return {
        "status": "processed",
        "direction": direction,
        "queue": vehicle_queues[direction]
    }