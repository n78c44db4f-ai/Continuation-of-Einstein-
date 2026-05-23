import numpy as np

# --- FUNDAMENTAL SYSTEM PARAMETERS ---
NUM_PIXELS = 200            # Total spatial grid size
PLANCK_FLOOR = 0.001        # Your fundamental framework baseline
DECAY_FACTOR = 0.999        # Material field retention factor
BETA_BACK_REACTION = 0.005  # Safety valve constant (prevents infinite gravity)

# --- INITIALIZE THE UNIFIED SYSTEM FIELDS ---
# Psi: The Material Matter Field (Initialized as a smooth, broad macro-wave)
x = np.linspace(-10, 10, NUM_PIXELS)
psi = np.exp(-0.2 * x**2)
psi = psi / np.sum(psi)     # Normalized probability distribution

# Theta: The 5D Cosmic Hum Field (Every pixel starts at your 0.001 base)
theta = np.ones(NUM_PIXELS) * PLANCK_FLOOR

# Simulating cosmic noise/chaos from collapsing stars and dark matter on the network
cosmic_noise = np.random.normal(0, 0.0001, size=NUM_PIXELS)
theta = np.maximum(0, theta + cosmic_noise)

print("--- 5D Unified Network & Matrix Clamp Simulator ---")
print(f"System Baseline Floor: {PLANCK_FLOOR}")
print(f"Grid Connected States: {NUM_PIXELS} pixels (Mycelium Web Simulation)")
print("Running network updates...\n")

# --- SIMULATION LOOP ---
# Running a frame-by-frame look at the block universe structure
for frame in range(1, 101):
    
    # 1. Apply the Core Update Equation
    # Psi(k+1) = [0.999 * Psi(k)] + [0.001 * Theta(k)]
    psi_next = (DECAY_FACTOR * psi) + (PLANCK_FLOOR * theta)
    
    # 2. Apply Back-Reaction Filter (The Safety Valve)
    # The material field spikes push back on the 5D hum to prevent mathematical explosions
    theta = np.maximum(1e-6, theta - (BETA_BACK_REACTION * psi_next))
    
    # 3. Calculate Intent Flux Range (J_theta)
    j_theta = np.max(psi_next)
    
    # 4. Check the Matrix Clamp Trigger Condition
    if j_theta >= PLANCK_FLOOR:
        print(f"[FRAME {frame:03d}] J_theta = {j_theta:.5f} >= {PLANCK_FLOOR} -> TRIGGER MITIGATED")
        
        # --- THE RANDOM OBSERVER EFFECT (WEIGHTED LOTTERY RULE) ---
        # Instead of a rigid single pixel, we convert the wave into a lottery pool
        probabilities = psi_next / np.sum(psi_next)
        pixel_indices = np.arange(NUM_PIXELS)
        
        # The system pulls a random location based on the wave's shape
        clamped_center = np.random.choice(pixel_indices, p=probabilities)
        
        # --- MULTI-PIXEL COHERENCE LOCK ---
        # Instead of collapsing into a single dot, the clamp locks an entire regional cluster
        psi_final = np.zeros(NUM_PIXELS)
        cluster_radius = 5  # The size of the macro-wave imprint
        
        start_idx = max(0, clamped_center - cluster_radius)
        end_idx = min(NUM_PIXELS, clamped_center + cluster_radius + 1)
        
        # The whole cluster locks into the block universe together
        psi_final[start_idx:end_idx] = 1.0 / (end_idx - start_idx)
        
        print(f" -> Matrix Clamp safely engaged on cluster center: Pixel #{clamped_center}")
        print(f" -> Macro-wave successfully imprinted across Pixels {start_idx} to {end_idx - 1}")
        print(" -> Framework stabilized. Infinite gravity avoided.")
        break
    else:
        # Wave propagates smoothly across the network fibers
        psi = psi_next
        if frame % 20 == 0:
            print(f"[FRAME {frame:03d}] J_theta = {j_theta:.5f} -> Wave flowing normally through the web...")

print("\n--- Simulation Complete ---")
