import re
import math

def password_strength(password: str) -> dict:
    strength = {"length": len(password), "score": 0, "issues": []}


    if len(password) < 12:
        strength["issues"].append("Password too short (min 12 chars).")
    else:
        strength["score"] += 2

    
    if re.search(r"[A-Z]", password):
        strength["score"] += 2
    else:
        strength["issues"].append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        strength["score"] += 2
    else:
        strength["issues"].append("Add lowercase letters.")

    if re.search(r"[0-9]", password):
        strength["score"] += 2
    else:
        strength["issues"].append("Add digits.")

    if re.search(r"[^A-Za-z0-9]", password):
        strength["score"] += 2
    else:
        strength["issues"].append("Add special characters.")

    
    if re.search(r"(1234|abcd|password|qwerty)", password.lower()):
        strength["issues"].append("Avoid common patterns or words.")


    charset = 0
    if re.search(r"[A-Z]", password): charset += 26
    if re.search(r"[a-z]", password): charset += 26
    if re.search(r"[0-9]", password): charset += 10
    if re.search(r"[^A-Za-z0-9]", password): charset += 32
    entropy = len(password) * math.log2(charset) if charset else 0
    strength["entropy_bits"] = round(entropy, 2)

    return strength


if __name__ == "__main__":
    pwd = input("Enter your password: ")
    result = password_strength(pwd)

    print("\n--- Password Analysis ---")
    print(f"Length: {result['length']} characters")
    print(f"Entropy: {result['entropy_bits']} bits")
    print(f"Score: {result['score']} / 10")

    if result["issues"]:
        print("\nWeaknesses detected:")
        for issue in result["issues"]:
            print(f"- {issue}")
    else:
        print("\nNo major weaknesses detected. Good job!")

    print("\n✅ Recommendations:")
    print("- Use at least 12 characters.")
    print("- Mix uppercase, lowercase, numbers, and symbols.")
    print("- Avoid dictionary words or predictable patterns.")
    print("- Prefer passphrases (e.g., 'BlueTiger!RunsFast2026').")
    print("- Never reuse passwords across accounts.")
    print("- Use a password manager and enable MFA.")