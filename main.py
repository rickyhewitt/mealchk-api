# mealchk-cli
# main.py
# ricky@rickyhewitt.dev
import argparse
import importlib
import sys

import mealchk

DEFAULT_PROVIDER = "local"


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Detect potential artificial or processed ingredients in food label images."
    )
    parser.add_argument(
        "-p",
        "--provider",
        default=DEFAULT_PROVIDER,
        help="Image recognition provider to use (e.g. local, gcloud, aws, openrouter). Default: %(default)s.",
    )
    parser.add_argument(
        "filenames",
        nargs="+",
        help="One or more image file paths to analyze.",
    )
    return parser.parse_args(argv)


def main():
    args = parse_args()

    # Import selected provider
    try:
        providermod = importlib.import_module("providers.%s" % args.provider)
    except ModuleNotFoundError:
        print(
            "Error: Invalid provider specified. The '%s' provider could not be loaded."
            % args.provider
        )
        sys.exit(1)

    # perform analysis on each filename
    for file_i in args.filenames:
        # TODO: Add support for http download
        # Convert image to a string
        text = providermod.image_to_string(file_i)
        # Perform analysis via mealchk
        result = mealchk.analyze(text)
        print("Ingredients list: \n", result["ingredients"])
        print("\n", "Warning: ", result["warnings"])


if __name__ == "__main__":
    main()
