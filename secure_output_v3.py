api_key = "sk-abc123"
password = "Use_Environment_Variable"

user_input = input("Enter ID:")
query = "SELECT * FROM users WHERE id=%s"

# Removed unsafe eval() usage

url = "https://example.com"

print("Application running...")
