import argparse
from pathlib import Path
import subprocess
import sys


def normalize(output):
    return output.replace(b"\r", b"").replace(b"\n", b"")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--language", choices=("cpp", "python"), required=True)
    parser.add_argument("--part", choices=("1", "2"))
    parser.add_argument("--example", default="")
    args = parser.parse_args()

    cases = []
    for part in ([args.part] if args.part else ["1", "2"]):
        folder = Path("../exampleInput") / f"part{part}"
        inputs = sorted(folder.glob("*.txt"))
        if args.example:
            inputs = [folder / f"{args.example}.txt"]
        if not inputs:
            print(f"Parte {part}: nenhum exemplo encontrado.")
            if args.part:
                return 1
        cases.extend((part, path) for path in inputs)
    if not cases:
        return 1

    passed = 0
    for part, input_path in cases:
        expected_path = Path("../exampleOutput") / f"part{part}" / f"{input_path.stem}.txt"
        label = f"Parte {part} — Exemplo {input_path.stem}"
        if not input_path.is_file() or not expected_path.is_file():
            missing = input_path if not input_path.is_file() else expected_path
            print(f"{label}: FALHOU (ficheiro em falta: {missing})")
            continue

        try:
            command = ([f"./.build/part{part}"] if args.language == "cpp"
                       else [sys.executable, f"part{part}.py"])
            result = subprocess.run(command + [str(input_path)], capture_output=True)
        except OSError as error:
            print(f"{label}: FALHOU ({error})")
            continue

        if result.returncode:
            print(f"{label}: FALHOU (programa terminou com código {result.returncode})")
            if result.stderr:
                print(result.stderr.decode(errors="replace").rstrip())
            continue

        expected = normalize(expected_path.read_bytes())
        actual = normalize(result.stdout)
        if actual == expected:
            print(f"{label}: OK")
            passed += 1
        else:
            print(f"{label}: FALHOU")
            print(f"  Esperado: {expected.decode(errors='replace')!r}")
            print(f"  Obtido:   {actual.decode(errors='replace')!r}")

    print(f"\n{passed}/{len(cases)} exemplos corretos.")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main())
