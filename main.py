import time
from smart_crosswalk import SmartCrosswalk


def main():
    print("=== Smart Pedestrian Crosswalk ===")
    print("Press Ctrl+C to stop.\n")

    crosswalk = SmartCrosswalk()

    try:
        while True:
            crosswalk.manage_crosswalk()
            if crosswalk.beacon_on:
                print("[ACTIVE] Pedestrian detected | Crosswalk Beacon ON")
            else:
                print("[IDLE] Crosswalk vacant | Crosswalk Beacon OFF")
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nShutting down Smart Crosswalk safely...")
    finally:
        crosswalk.cleanup()


if __name__ == "__main__":
    main()
