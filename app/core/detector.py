import re

def analyze_threat(payload: str) -> tuple[str, int]:
    """
    Menganalisis payload dan mengembalikan (jenis_ancaman, severity)
    Severity: 1=Low, 2=Medium, 3=High
    """
    payload = payload.upper()
    
    # 1. Deteksi SQL Injection
    sqli_patterns = [
        r"UNION\s+SELECT", 
        r"OR\s+1=1", 
        r"DROP\s+TABLE", 
        r"--", 
        r"SLEEP\("
    ]
    for pattern in sqli_patterns:
        if re.search(pattern, payload):
            return "SQL Injection", 3 # High
            
    # 2. Deteksi XSS
    xss_patterns = [
        r"<SCRIPT>", 
        r"ALERT\(", 
        r"ONERROR="
    ]
    for pattern in xss_patterns:
        if re.search(pattern, payload):
            return "XSS Attack", 3 # High

    # 3. Jika aman
    return "None", 1 # Low