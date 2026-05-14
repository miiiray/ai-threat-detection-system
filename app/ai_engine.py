def detect_threat(data):
    score = 0

    # Basit risk hesaplama (AI simülasyonu)
    if data.speed > 300:
        score += 0.3
    if data.altitude > 5000:
        score += 0.3
    if data.temperature > 80:
        score += 0.2
    if data.battery < 20:
        score += 0.2

    if score >= 0.5:
        return {
            "threat_score": round(score, 2),
            "status": "THREAT"
        }

    return {
        "threat_score": round(score, 2),
        "status": "SAFE"
    }