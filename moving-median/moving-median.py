def moving_median(values, window_size):
    """
    Compute the rolling median for each window position.
    """
    # Write code here
    medians = []
    
    for i in range(window_size, len(values) + 1):

        sub = sorted(values[i - window_size:i])
        if len(sub) % 2 == 0:
            medians.append((sub[len(sub) // 2 - 1] + sub[len(sub) // 2]) / 2)
        else:
            medians.append(sub[len(sub) // 2])
        
    return medians