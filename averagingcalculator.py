def universal_average_filter():
    print("=" * 50)
    print("UNIVERSAL AVERAGE FILTER CALCULATOR")
    print("=" * 50)
    
    # User enters ANY kernel size
    size = int(input("Enter kernel size (e.g., 2, 3, 4, 5, etc.): "))
    
    # Auto-calculate fraction
    num_pixels = size * size
    fraction = 1 / num_pixels
    
    print(f"\nKernel: {size}×{size}")
    print(f"Number of pixels: {num_pixels}")
    print(f"Fraction: 1/{num_pixels} = {fraction:.6f}")
    
    # Get pixel values
    print(f"\nEnter {num_pixels} pixel values:")
    total = 0
    
    for i in range(size):
        for j in range(size):
            value = int(input(f"Pixel [{i+1}][{j+1}]: "))
            total += value
    
    # Calculate result
    result = total * fraction
    
    # Display
    print("\n" + "-" * 50)
    print(f"Sum of all pixels: {total}")
    print(f"Formula: {total} × (1/{num_pixels})")
    print(f"Calculation: {total} × {fraction:.6f}")
    print(f"\n▶ OUTPUT PIXEL: {result:.2f}")
    print("-" * 50)

# Run it
universal_average_filter()