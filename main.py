import time
from time import sleep

from smart_crosswalk import SmartCrosswalk


def main():
    print("=== Smart Pedestrian Crosswalk ===")
    print("Press Ctrl+C to stop.\n")

    crosswalk = SmartCrosswalk()

    try:
        while True:
            print("DO YOUR THINGS")
            crosswalk.set_beacon(True)
            sleep(0.5)
            crosswalk.set_beacon(False)
            sleep(0.5)
    except KeyboardInterrupt:
        print("\nShutting down Smart Crosswalk safely...")
    finally:
        crosswalk.cleanup()


if __name__ == "__main__":
    main()
