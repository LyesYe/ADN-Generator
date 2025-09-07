#!/usr/bin/env python3
"""
DNA Verification Simulation - Octopouce Project
A tool to verify and simulate DNA sequences with immersive visualization.
"""

import sys
import os
import time
import threading
import random
from pathlib import Path

try:
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d import Axes3D
    import numpy as np
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    print("Warning: matplotlib not available. 3D visualization will be disabled.")

try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False
    print("Warning: pygame not available. Audio alerts will be disabled.")

# Expected DNA sequence for verification
EXPECTED_SEQUENCE = "ATGCGTACGTTAG"

# Color codes for terminal output
class Colors:
    BLUE = '\033[94m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    BLINK = '\033[5m'
    ENDC = '\033[0m'

def read_dna_file(filepath):
    """Read DNA sequence from file."""
    try:
        with open(filepath, 'r') as file:
            content = file.read().strip().upper()
            # Remove any whitespace or newlines
            content = ''.join(content.split())
            return content
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

def verify_dna_sequence(sequence):
    """Verify if the DNA sequence matches the expected one."""
    return sequence == EXPECTED_SEQUENCE

def create_dna_helix_data():
    """Generate 3D coordinates for DNA double helix."""
    t = np.linspace(0, 4*np.pi, 100)
    
    # First strand
    x1 = np.cos(t)
    y1 = np.sin(t)
    z1 = t
    
    # Second strand (opposite phase)
    x2 = np.cos(t + np.pi)
    y2 = np.sin(t + np.pi)
    z2 = t
    
    return (x1, y1, z1), (x2, y2, z2)

def animate_dna_helix():
    """Create animated 3D DNA helix visualization."""
    if not MATPLOTLIB_AVAILABLE:
        print("3D visualization not available. Install matplotlib to enable.")
        return
    
    fig = plt.figure(figsize=(10, 8))
    fig.patch.set_facecolor('black')
    ax = fig.add_subplot(111, projection='3d')
    ax.set_facecolor('black')
    
    # Set up the plot
    ax.set_xlim([-2, 2])
    ax.set_ylim([-2, 2])
    ax.set_zlim([0, 12])
    ax.set_title('DNA SEQUENCE VISUALIZATION', color='#0203f7', fontsize=16, fontweight='bold')
    
    # Hide axes for cleaner look
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    
    strand1, strand2 = create_dna_helix_data()
    
    def animate(frame):
        ax.clear()
        ax.set_facecolor('black')
        ax.set_xlim([-2, 2])
        ax.set_ylim([-2, 2])
        ax.set_zlim([0, 12])
        ax.set_title('DNA SEQUENCE VISUALIZATION', color='#0203f7', fontsize=16, fontweight='bold')
        
        # Rotate the helix
        rotation = frame * 0.1
        x1_rot = strand1[0] * np.cos(rotation) - strand1[1] * np.sin(rotation)
        y1_rot = strand1[0] * np.sin(rotation) + strand1[1] * np.cos(rotation)
        
        x2_rot = strand2[0] * np.cos(rotation) - strand2[1] * np.sin(rotation)
        y2_rot = strand2[0] * np.sin(rotation) + strand2[1] * np.cos(rotation)
        
        # Plot the strands
        ax.plot(x1_rot, y1_rot, strand1[2], color='#0203f7', linewidth=3, alpha=0.8)
        ax.plot(x2_rot, y2_rot, strand2[2], color='white', linewidth=3, alpha=0.8)
        
        # Add connecting lines (base pairs)
        for i in range(0, len(strand1[0]), 5):
            ax.plot([x1_rot[i], x2_rot[i]], [y1_rot[i], y2_rot[i]], [strand1[2][i], strand2[2][i]], 
                   color='#0203f7', alpha=0.5, linewidth=1)
        
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_zticks([])
    
    # Start animation
    from matplotlib.animation import FuncAnimation
    ani = FuncAnimation(fig, animate, frames=200, interval=50, repeat=True)
    
    plt.show()

def play_alert_sound():
    """Play alert sound if pygame is available."""
    if not PYGAME_AVAILABLE:
        return
    
    try:
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
        # Generate a simple beep sound
        duration = 0.5
        sample_rate = 22050
        frames = int(duration * sample_rate)
        
        # Create stereo array (2 channels)
        arr = np.zeros((frames, 2))
        
        # Create a beep pattern for both channels
        for i in range(frames):
            beep_value = np.sin(2 * np.pi * 800 * i / sample_rate) * 0.3
            arr[i][0] = beep_value  # Left channel
            arr[i][1] = beep_value  # Right channel
        
        sound = pygame.sndarray.make_sound((arr * 32767).astype(np.int16))
        
        # Play multiple beeps
        for _ in range(3):
            sound.play()
            time.sleep(0.8)
            
    except Exception as e:
        # Silently handle audio errors to not interrupt the experience
        pass

def display_alert_sequence():
    """Display the immersive alert sequence."""
    messages = [
        "DNA MATCH CONFIRMED",
        "DNA SEQUENCE SHOWS SIGNS OF LIFE!",
        "",
        "ORGANISM IS AWAKENING!",
        "THE DNA IS ALIVE! INITIATING EMERGENCY PROTOCOLS!",
        "",
        "WARNING: UNCONTROLLED REPLICATION DETECTED",
        "ALERT: VIRAL ENTITY ACTIVATION IN PROGRESS",
        "CRITICAL: CONTAINMENT BREACH IMMINENT",
        "EMERGENCY: OCTOPOUCE PROTOCOL ACTIVATED"
    ]
    
    print(f"\n{Colors.GREEN}{Colors.BOLD}DNA MATCH CONFIRMED{Colors.ENDC}")
    time.sleep(1)
    print(f"{Colors.GREEN}{Colors.BOLD}DNA SEQUENCE SHOWS SIGNS OF LIFE!{Colors.ENDC}")
    time.sleep(2)
    
    # Start audio alerts in background
    if PYGAME_AVAILABLE:
        audio_thread = threading.Thread(target=play_alert_sound)
        audio_thread.daemon = True
        audio_thread.start()
    
    # Display escalating alerts
    for i, message in enumerate(messages[3:], 3):
        if message:
            if i < 6:
                print(f"\n{Colors.RED}{Colors.BOLD}{Colors.BLINK}{message}{Colors.ENDC}")
            else:
                print(f"\n{Colors.RED}{Colors.BOLD}{message}{Colors.ENDC}")
        time.sleep(0.8)
    
    # Rapid fire warnings
    print(f"\n{Colors.RED}{Colors.BLINK}" + "="*60 + f"{Colors.ENDC}")
    for _ in range(10):
        print(f"{Colors.RED}{Colors.BOLD}!!! VIRUS OCTOPOUCE ACTIVATED !!!{Colors.ENDC}")
        time.sleep(0.3)
    print(f"{Colors.RED}{Colors.BLINK}" + "="*60 + f"{Colors.ENDC}")

def main():
    """Main function to run the DNA verification simulation."""
    print(f"{Colors.BLUE}{Colors.BOLD}")
    print("="*60)
    print("    DNA VERIFICATION SIMULATION - OCTOPOUCE PROJECT")
    print("="*60)
    print(f"{Colors.ENDC}")
    
    if len(sys.argv) != 2:
        print(f"\nUsage: python simulate.py <dna_file>")
        print(f"Example: python simulate.py target_adn.txt")
        sys.exit(1)
    
    dna_file = sys.argv[1]
    
    print(f"\n{Colors.WHITE}Reading DNA file: {dna_file}{Colors.ENDC}")
    
    # Read the DNA sequence
    sequence = read_dna_file(dna_file)
    if sequence is None:
        sys.exit(1)
    
    print(f"{Colors.WHITE}Sequence length: {len(sequence)} base pairs{Colors.ENDC}")
    print(f"{Colors.WHITE}Analyzing sequence...{Colors.ENDC}")
    
    # Simulate processing time
    for i in range(3):
        print(".", end="", flush=True)
        time.sleep(1)
    print("\n")
    
    # Verify the sequence
    if verify_dna_sequence(sequence):
        # Correct sequence - trigger the immersive experience
        display_alert_sequence()
        
        print(f"\n{Colors.BLUE}{Colors.BOLD}Launching 3D DNA visualization...{Colors.ENDC}")
        time.sleep(2)
        
        # Launch 3D visualization
        animate_dna_helix()
        
    else:
        # Incorrect sequence
        print(f"{Colors.RED}Wrong DNA file. Sequence does not match.{Colors.ENDC}")
        print(f"{Colors.RED}Please verify your data and try again.{Colors.ENDC}")
        print(f"\n{Colors.WHITE}Expected: {EXPECTED_SEQUENCE}{Colors.ENDC}")
        print(f"{Colors.WHITE}Received: {sequence}{Colors.ENDC}")

if __name__ == "__main__":
    main()