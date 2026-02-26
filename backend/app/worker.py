import os
import time


def main() -> None:
    tick_seconds = int(os.getenv("CONTENTFORGE_WORKER_TICK_SECONDS", "15"))
    print(f"[worker] started (tick={tick_seconds}s)")
    while True:
        # Placeholder loop for SQS-driven jobs in later days.
        print("[worker] heartbeat")
        time.sleep(tick_seconds)


if __name__ == "__main__":
    main()
