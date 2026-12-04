import os
import sys

LINE = "Two stars. Staff feeds on schedule but cries at closed doors, and last week he renamed me on the vet paperwork again."

def main():
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    else:
        print("MAKEFUN_OUTPUT_DIR environment variable not set.")

if __name__ == "__main__":
    main()