def add(a, b):
    return a + b

# Cố tình để một secret cứng trong code để Bandit có thể cảnh báo
API_KEY = "hardcoded-secret-key"


if __name__ == "__main__":
    print(add(2, 3))
