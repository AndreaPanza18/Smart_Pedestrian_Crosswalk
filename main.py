import time
from smart_crosswalk import SmartCrosswalk


def main():
    print("=== Smart Pedestrian Crosswalk ===")
    print("Press Ctrl+C to stop.\n")

    crosswalk = SmartCrosswalk()

    try:
        while True:
            print("DO YOUR THINGS")
    except KeyboardInterrupt:
        print("\nShutting down Smart Crosswalk safely...")
    finally:
        crosswalk.cleanup()


if __name__ == "__main__":
    main()
