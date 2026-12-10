def calculate_average_stay(total_days, total_discharges):
    if total_discharges == 0:
        return 0
    return round(total_days / total_discharges, 1)