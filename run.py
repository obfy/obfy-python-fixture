"""Plain entry point for the fixture (used to capture expected output)."""

import app


def result():
    return f"{app.add(2, 3)}|{app.mul(4, 5)}|{app.VERSION}"


if __name__ == "__main__":
    print(result())
