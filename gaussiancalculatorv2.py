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
    
    # Set kernel with pre-normalized weights
    if choice == 1:
        size = 3
        weights = [
            [1/16, 2/16, 1/16],
            [2/16, 4/16, 2/16],
            [1/16, 2/16, 1/16]
        ]
        weight_sum = 1  # Already normalized this value 
        
    elif choice == 2:
        size = 5
        weights = [
            [1/273, 4/273, 7/273, 4/273, 1/273],
            [4/273, 16/273, 26/273, 16/273, 4/273],
            [7/273, 26/273, 41/273, 26/273, 7/273],
            [4/273, 16/273, 26/273, 16/273, 4/273],
            [1/273, 4/273, 7/273, 4/273, 1/273]
        ]
        weight_sum = 1
        
    else:
        size = 7
        weights = [
            [0/1003, 0/1003, 1/1003, 2/1003, 1/1003, 0/1003, 0/1003],
            [0/1003, 3/1003, 13/1003, 22/1003, 13/1003, 3/1003, 0/1003],
            [1/1003, 13/1003, 59/1003, 97/1003, 59/1003, 13/1003, 1/1003],
            [2/1003, 22/1003, 97/1003, 159/1003, 97/1003, 22/1003, 2/1003],
            [1/1003, 13/1003, 59/1003, 97/1003, 59/1003, 13/1003, 1/1003],
            [0/1003, 3/1003, 13/1003, 22/1003, 13/1003, 3/1003, 0/1003],
            [0/1003, 0/1003, 1/1003, 2/1003, 1/1003, 0/1003, 0/1003]
        ]
        weight_sum = 1
    
    # Display kernel
    print(f"\n{size}×{size} GAUSSIAN KERNEL (normalized):")
    for row in weights:
        print([f"{x:.4f}" for x in row])
    print(f"\nSum of weights = {weight_sum}")
    
    # Get pixel values
    num_pixels = size * size
    print(f"\nEnter {num_pixels} pixel values:")
    
    pixels = []
    for i in range(size):
        for j in range(size):
            value = int(input(f"P[{i+1}][{j+1}]: "))
            pixels.append(value)
    
    # Calculate (no division needed!)
    result = 0
    idx = 0
    
    print("\n" + "-" * 50)
    print("CALCULATION:")
    
    for i in range(size):
        for j in range(size):
            product = pixels[idx] * weights[i][j]
            result += product
            print(f"P[{i+1}][{j+1}]={pixels[idx]:3d} × W={weights[i][j]:.4f} = {product:.2f}")
            idx += 1
    
    print("-" * 50)
    print(f"\n▶ OUTPUT PIXEL: {result:.2f}")
    print("-" * 50)

# Run it
gaussian_calculator()