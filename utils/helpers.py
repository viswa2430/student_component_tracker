def calculate_cia(mid, end, assignment, test, jostel, library):
    total = mid + end + assignment + test + jostel + library
    status = "Eligible" if total >= 40 else "Not Eligible"
    return total, status
