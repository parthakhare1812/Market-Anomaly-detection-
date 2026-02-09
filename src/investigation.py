false_positive_log = []

def mark_false_positive(record_id):
    false_positive_log.append(record_id)

def is_false_positive(record_id):
    return record_id in false_positive_log
