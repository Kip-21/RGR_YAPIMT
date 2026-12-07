import csv
import math
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROGRAM = ROOT / "code" / "build" / "lab4.exe"
RESULTS = Path(__file__).with_name("results.csv")
NUMBER_PATTERN = re.compile(r"f\(x\) = ([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)")


def run_program(input_text):
    completed = subprocess.run(
        [str(PROGRAM)],
        input=(input_text + "\n").encode("ascii"),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    return completed.returncode, completed.stdout.decode("utf-8", errors="replace")


def main():
    if not PROGRAM.is_file():
        raise SystemExit("Сначала соберите программу командой .\\code\\build.bat")

    cases = [
        ("0.5", "value"),
        ("1", "value"),
        ("2", "value"),
        ("0.36787944117144233", "value"),
        ("0", "domain"),
        ("-1", "domain"),
        ("abc", "parse"),
    ]
    rows = []
    failures = []

    for number, (input_text, kind) in enumerate(cases, start=1):
        return_code, output = run_program(input_text)
        if kind == "value":
            x = float(input_text)
            expected_value = x * math.log(x)
            expected = format(expected_value, ".17e")
            match = NUMBER_PATTERN.search(output)
            if match is None:
                actual = output.strip()
                passed = False
            else:
                actual = match.group(1)
                actual_value = float(actual)
                passed = return_code == 0 and math.isclose(
                    actual_value, expected_value, rel_tol=1e-14, abs_tol=1e-15
                )
        elif kind == "domain":
            expected = "Ошибка области определения"
            passed = return_code == 1 and "конечным положительным" in output
            actual = expected if passed else output.strip().replace("\n", " ")
        else:
            expected = "Ошибка разбора ввода"
            passed = return_code == 1 and "введите одно число" in output
            actual = expected if passed else output.strip().replace("\n", " ")

        rows.append(
            {
                "№ теста": number,
                "Входное значение": input_text,
                "Ожидаемый результат": expected,
                "Фактический результат": actual,
            }
        )
        if not passed:
            failures.append((number, input_text, return_code, output.strip()))

    with RESULTS.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    summary = f"Проверено тестов: {len(rows)}; успешно: {len(rows) - len(failures)}; ошибок: {len(failures)}"
    Path(__file__).with_name("test-summary.txt").write_text(summary + "\n", encoding="utf-8")
    print(summary)
    for number, input_text, return_code, output in failures:
        print(f"Тест {number}, ввод {input_text!r}, код {return_code}: {output}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
