lazy_excuse = "Sorry I'm late — my smartwatch logged my sprint to the bus as a workout and rewarded me with a rest day."

def run():
    import os, sys
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(lazy_excuse)
    except OSError as e:
        sys.stderr.write(f"Error: {e}\n")
        sys.exit(1)
    print(lazy_excuse)

if __name__ == "__main__":
    run()