import sys

_ON = sys.stdout.isatty()


def c(text, code):
    return f"\033[{code}m{text}\033[0m" if _ON else text


def green(t): return c(t, 92)
def red(t): return c(t, 91)
def yellow(t): return c(t, 93)
def cyan(t): return c(t, 96)
def bold(t): return c(t, 1)
