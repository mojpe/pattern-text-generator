import argparse

from pattern_generator import generate


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate text from an S/T pattern.")
    parser.add_argument("pattern", help="letters S and T, for example STS")
    parser.add_argument("count", type=int, help="number of words to produce")

    args = parser.parse_args(argv)

    try:
        print(generate(args.pattern, args.count))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
