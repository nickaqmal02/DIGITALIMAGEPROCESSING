def gaussian_calculator():
    print("=" * 50)
    print("GAUSSIAN FILTER CALCULATOR")
    print("=" * 50)
    
    # Choose kernel size
    print("\nChoose kernel size:")
    print("1. 3×3")
    print("2. 5×5")
    print("3. 7×7")
    choice = int(input("Enter choice (1, 2, or 3): "))
    
    # Set kernel based on choice
    if choice == 1:
        size = 3
        weights = [
            [1/16, 2/16, 1/16],
            [2/16, 4/16, 2/16],
            [1/16, 2/16, 1/16]
        ]
        weight_sum = 1
        
    elif choice == 2:
        size = 5
        weights = [
            [1, 4, 6, 4, 1],
            [4, 16, 24, 16, 4],
            [6, 24, 36, 24, 6],
            [4, 16, 24, 16, 4],
            [1, 4, 6, 4, 1]
        ]
        weight_sum = 256
        
    else:
        size = 7
        weights = [
            [1, 6, 15, 20, 15, 6, 1],
            [6, 36, 90, 120, 90, 36, 6],
            [15, 90, 225, 300, 225, 90, 15],
            [20, 120, 300, 400, 300, 120, 20],
            [15, 90, 225, 300, 225, 90, 15],
            [6, 36, 90, 120, 90, 36, 6],
            [1, 6, 15, 20, 15, 6, 1]
        ]
        weight_sum = 1003
    
    # Display kernel
    print(f"\n{size}×{size} GAUSSIAN KERNEL:")
    for row in weights:
        print(row)
    print(f"\nSum of weights = {weight_sum}")
    print(f"Normalization = 1/{weight_sum}")
    
    # Get pixel values
    num_pixels = size * size
    print(f"\nEnter {num_pixels} pixel values:")
    
    pixels = []
    for i in range(size):
        for j in range(size):
            value = int(input(f"P[{i+1}][{j+1}]: "))
            pixels.append(value)
    
    # Calculate
    weighted_sum = 0
    idx = 0
    
    print("\n" + "-" * 50)
    print("CALCULATION:")
    
    for i in range(size):
        for j in range(size):
            product = pixels[idx] * weights[i][j]
            weighted_sum += product
            print(f"P[{i+1}][{j+1}]={pixels[idx]:3d} × W={weights[i][j]:3d} = {product:5d}")
            idx += 1
    
    # Result
    result = weighted_sum / weight_sum
    
    print("-" * 50)
    print(f"Weighted sum: {weighted_sum}")
    print(f"Divide by: {weight_sum}")
    print(f"\n▶ OUTPUT PIXEL: {result:.2f}")
    print("-" * 50)

# Run it
gaussian_calculator()