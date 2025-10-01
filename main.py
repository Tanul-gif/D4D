# main.py
import argparse
from pdf_parser import parse_eob
from verifier import verify_claim
from reporter import save_json, generate_html

def main():
    parser = argparse.ArgumentParser(description="Dental Insurance Settlement Checker")
    parser.add_argument("--pdf", required=True, help="Path to insurance EOB PDF")
    parser.add_argument("--estimate", required=True, type=float, help="Patient estimated responsibility")
    parser.add_argument("--out", default="output", help="Output file prefix (without extension)")
    args = parser.parse_args()

    # 1. Parse PDF
    eob = parse_eob(args.pdf)

    # 2. Verify claim
    report = verify_claim(args.estimate, eob)

    # 3. Save outputs
    save_json(report, f"{args.out}.json")
    generate_html(report, f"{args.out}.html")

    print(f"[OK] Verification complete → {args.out}.json / {args.out}.html")

if __name__ == "__main__":
    main()
