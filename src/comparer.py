def analyze_changes(old_text, new_text):
    if old_text == new_text:
        return {
            "changed": False,
            "difference_size": 0
        }

    difference_size = abs(len(new_text) - len(old_text))

    return {
        "changed": True,
        "difference_size": difference_size
    }
