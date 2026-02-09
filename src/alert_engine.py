def prioritize_alert(zscore_flag, ml_flag):
    if zscore_flag and ml_flag:
        return "HIGH"
    if zscore_flag or ml_flag:
        return "MEDIUM"
    return "LOW"
