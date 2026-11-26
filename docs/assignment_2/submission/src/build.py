"""Build the Assignment 2 report: inject SVG diagrams into report.html and print it to PDF with Chrome.

Usage:  python3 build.py
Output: ../BaKheo_A2_TaskAnalysis_Scenarios_Flows.html and .pdf
"""
import pathlib
import subprocess

from flows import all_svgs

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
NAME = "BaKheo_A2_TaskAnalysis_Scenarios_Flows"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def main():
    html = (HERE / "report.html").read_text(encoding="utf-8")
    for key, svg in all_svgs().items():
        token = "{{" + key + "}}"
        assert token in html, f"missing placeholder {token}"
        html = html.replace(token, svg)
    assert "{{" not in html, "unreplaced placeholder"
    (HERE / "_build").mkdir(exist_ok=True)
    html_path = HERE / "_build" / f"{NAME}.html"
    html_path.write_text(html, encoding="utf-8")
    pdf_path = OUT / f"{NAME}.pdf"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, capture_output=True)
    print(pdf_path)


if __name__ == "__main__":
    main()
