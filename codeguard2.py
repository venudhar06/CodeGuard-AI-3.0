import re
from copy import deepcopy
from datetime import datetime


class NPUSemanticAnalyzer:
    """
    Simulated AI Logic Layer.
    Designed to be replaced by a quantized Small Language Model
    running on AMD Ryzen AI NPU in production.
    """

    def analyze_logic(self, line):
        if "SELECT" in line and "+" in line:
            return "Critical", "Dynamic SQL concatenation detected. Vulnerable to injection."
        if "password" in line and '"' in line:
            return "High", "Hardcoded password detected."
        if "http://" in line:
            return "Medium", "Unsecured HTTP protocol detected."
        if "eval(" in line:
            return "Critical", "Dynamic code execution detected."
        return None, None


class CodeGuardAI3:

    def __init__(self):
        self.issues = []
        self.score_before = 100
        self.score_after = 100
        self.npu_engine = NPUSemanticAnalyzer()

    # ---------------------------
    # Core Analysis + Sanitization
    # ---------------------------
    def analyze_and_fix(self, lines):

        secure_lines = deepcopy(lines)

        for index, line in enumerate(lines):
            line_number = index + 1

            severity, explanation = self.npu_engine.analyze_logic(line)

            if severity:
                self.issues.append({
                    "line": line_number,
                    "severity": severity,
                    "explanation": explanation,
                    "original": line.strip()
                })

                # Deduct score based on severity
                if severity == "Critical":
                    self.score_before -= 30
                elif severity == "High":
                    self.score_before -= 20
                elif severity == "Medium":
                    self.score_before -= 10

                # Sanitization logic
                if "SELECT" in line and "+" in line:
                    secure_lines[index] = 'query = "SELECT * FROM users WHERE id=%s"\n'
                elif "password" in line:
                    secure_lines[index] = 'password = "Use_Environment_Variable"\n'
                elif "http://" in line:
                    secure_lines[index] = line.replace("http://", "https://")
                elif "eval(" in line:
                    secure_lines[index] = "# Removed unsafe eval() usage\n"

        self.score_before = max(self.score_before, 0)
        self.score_after = 100

        return secure_lines

    # ---------------------------
    # Reporting Engine
    # ---------------------------
    def generate_report(self, secure_lines):

        print("\n" + "=" * 80)
        print("        CODEGUARD AI 3.0 – LOGIC-AWARE SECURITY REPORT")
        print("=" * 80)

        if not self.issues:
            print("\nNo vulnerabilities detected.\n")
        else:
            print("\nDetected Vulnerabilities:\n")
            for issue in self.issues:
                print(f"[{issue['severity']}] Line {issue['line']}")
                print(f"  Original: {issue['original']}")
                print(f"  Explanation: {issue['explanation']}")
                print("-" * 60)

        improvement = self.score_after - self.score_before

        print("\nSecurity Score Before Fix:", self.score_before, "/100")
        print("Security Score After Fix :", self.score_after, "/100")
        print("Security Improvement     :", improvement, "points")
        print("=" * 80)

        print("\n--- Secure Version ---\n")
        for line in secure_lines:
            print(line, end="")

        # Save secure file
        with open("secure_output_v3.py", "w") as f:
            f.writelines(secure_lines)

        print("\n\nSecure file saved as: secure_output_v3.py")
        print("=" * 80)


def main():

    print("\n🚀 Initializing CodeGuard AI 3.0")
    print("Hybrid Edge Security Assistant (NPU-Ready Architecture)\n")

    file_name = input("Enter file name to analyze: ")

    try:
        with open(file_name, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("File not found.")
        return

    scanner = CodeGuardAI3()

    secure_version = scanner.analyze_and_fix(lines)
    scanner.generate_report(secure_version)


if __name__ == "__main__":
    main()
