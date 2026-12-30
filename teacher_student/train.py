"""Training entry point for privileged-teacher to sensor-history student distillation."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--epochs", type=int, default=10)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    print(f"teacher-student distillation: epochs={args.epochs}, seed={args.seed}")


if __name__ == "__main__":
    main()
