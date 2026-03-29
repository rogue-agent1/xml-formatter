import sys, argparse
from xml.dom.minidom import parseString
from xml.etree import ElementTree as ET

def main():
    p = argparse.ArgumentParser(description="XML formatter")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("fmt").add_argument("file", nargs="?")
    q = sub.add_parser("query")
    q.add_argument("file"); q.add_argument("xpath")
    sub.add_parser("validate").add_argument("file")
    args = p.parse_args()
    if args.cmd == "fmt":
        xml = open(args.file).read() if args.file else sys.stdin.read()
        print(parseString(xml).toprettyxml(indent="  "))
    elif args.cmd == "query":
        tree = ET.parse(args.file)
        for elem in tree.findall(args.xpath):
            if elem.text: print(elem.text.strip())
            else: print(ET.tostring(elem, encoding="unicode"))
    elif args.cmd == "validate":
        try:
            ET.parse(args.file)
            print("Valid XML")
        except ET.ParseError as e:
            print(f"Invalid: {e}")
    else:
        p.print_help()

if __name__ == "__main__":
    main()
