import math

# --- 1. Dictionary List (Common Words) ---
COMMON_WORDS = {"password", "123456", "qwerty", "admin", "welcome", "letmein", "football", "abc123"}

# --- 2. Entropy Calculation Function ---
def calculate_entropy(password):
    """पासवर्ड की एंट्रॉपी (बिट्स में) कैलकुलेट करता है।"""
    if not password:
        return 0.0
    
    pool_size = 0
    if any(c.islower() for c in password): pool_size += 26
    if any(c.isupper() for c in password): pool_size += 26
    if any(c.isdigit() for c in password): pool_size += 10
    if any(not c.isalnum() for c in password): pool_size += 32
    
    if pool_size == 0:
        return 0.0
    return len(password) * math.log2(pool_size)

# --- 3. Common Word Detection ---
def contains_common_word(password):
    """चेक करता है कि पासवर्ड में कोई आम शब्द है या नहीं।"""
    lower_pass = password.lower()
    return any(word in lower_pass for word in COMMON_WORDS)

# --- 4. Evaluate Strength & Suggestions ---
def evaluate_password_strength(password):
    """पासवर्ड की मज़बूती को स्कोर (0-4) करता है और सुझाव देता है।"""
    suggestions = []
    score = 0
    
    # नियम चेक करें
    if len(password) >= 12: 
        score += 1
    else: 
        suggestions.append("Add more length (at least 12 characters).")
    
    if any(c.isupper() for c in password) and any(c.islower() for c in password): 
        score += 1
    else: 
        suggestions.append("Mix uppercase and lowercase letters.")
    
    if any(c.isdigit() for c in password): 
        score += 1
    else: 
        suggestions.append("Add at least one digit.")
    
    if any(not c.isalnum() for c in password): 
        score += 1
    else: 
        suggestions.append("Add a special character (e.g., @, #, $).")
    
    # अगर कॉमन वर्ड है, तो स्कोर 0 कर दें
    if contains_common_word(password):
        score = 0
        suggestions.append("Avoid common dictionary words.")
        
    return score, suggestions

# --- 5. Coloured Score Bar Display ---
def display_strength_bar(score):
    """टर्मिनल में कलर-कोडेड बार दिखाता है।"""
    # ANSI Color Codes
    colors = {0: '\033[91m', 1: '\033[91m', 2: '\033[93m', 3: '\033[92m', 4: '\033[92m'}
    labels = {0: 'WEAK', 1: 'WEAK', 2: 'MEDIUM', 3: 'STRONG', 4: 'VERY STRONG'}
    
    color = colors.get(score, '\033[0m')
    # बार बनाना (भरा हुआ और खाली)
    bar = '█' * (score * 5) + '░' * ((4 - score) * 5)
    print(f"Strength: {color}{bar} {labels[score]}\033[0m")

# --- 6. Main Execution Block (20 Sample Passwords) ---
if __name__ == "__main__":
    # 20 Sample Passwords की लिस्ट
    sample_passwords = [
        "123456", "password", "qwerty", "admin", "letmein", "P@ssw0rd!2024",
        "abc123", "HelloWorld", "123456789012", "MyPass2024", "Short1!",
        "SecurePass12", "ILovePython2024", "SuperSecret123", "MyDogIsAwesome",
        "Complex@12345", "X9$kL!2pQ@5z", "Tr0ub4dor&3x", "G7#vB1@mN$4p", "CorrectHorseBatteryStaple1!"
    ]
    
    print("==================================================")
    print("       PASSWORD STRENGTH CHECKER (20 SAMPLES)     ")
    print("==================================================\n")
    
    for pwd in sample_passwords:
        print(f"Password: {pwd}")
        
        score, suggestions = evaluate_password_strength(pwd)
        entropy = calculate_entropy(pwd)
        
        display_strength_bar(score)
        print(f"Entropy: {entropy:.2f} bits")
        
        if suggestions:
            print("Suggestions:")
            for s in suggestions:
                print(f" - {s}")
        else:
            print("✅ Perfect Password!")
        
        print("-" * 50) # सेपरेटर