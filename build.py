import subprocess
import sys

def run_tests():
    print("Запуск тестов...")
    result = subprocess.run([sys.executable, "-m", "pytest", "tests/"], cwd=".")
    if result.returncode != 0:
        print("Тесты не пройдены! Сборка отменена.")
        sys.exit(1)
    print("Все тесты пройдены.")

def build_exe():
    print("Сборка .exe...")
    subprocess.run([
        sys.executable, "-m", "PyInstaller",
        "--onefile", "--console",
        "--add-data", "src;src",
        "src/fibonacci_excel.py"
    ], cwd=".")
    print("fibonacci_excel.exe создан в папке dist/")

if __name__ == "__main__":
    run_tests()
    build_exe()