"""Command line: python -m textkit count|title|reverse [FILE]."""
import argparse
import io
import sys

from textkit.words import count_words, reverse_words, title_case

PER_LINE = {"title": title_case, "reverse": reverse_words}


def utf8(stream):
    """Use UTF-8 on a real console or pipe, whatever the platform's default encoding is."""
    if isinstance(stream, io.TextIOWrapper):
        stream.reconfigure(encoding="utf-8")
    return stream


def read_text(path):
    if path == "-":
        return utf8(sys.stdin).read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def main(argv=None):
    parser = argparse.ArgumentParser(prog="textkit", description="Small text helpers.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, help_text in (("count", "print the number of words"),
                            ("title", "title-case each line"),
                            ("reverse", "reverse the words of each line")):
        p = sub.add_parser(name, help=help_text)
        p.add_argument("file", nargs="?", default="-", help="input file, or - for stdin (default)")
    args = parser.parse_args(argv)

    try:
        text = read_text(args.file)
    except (OSError, UnicodeDecodeError) as e:
        reason = e.strerror if isinstance(e, OSError) and e.strerror else str(e)
        print(f"textkit: error: {args.file}: {reason}", file=sys.stderr)
        return 1

    out = utf8(sys.stdout)
    if args.command == "count":
        print(count_words(text), file=out)
    else:
        helper = PER_LINE[args.command]
        for line in text.splitlines():
            print(helper(line), file=out)
    return 0
