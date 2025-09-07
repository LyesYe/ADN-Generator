#!/usr/bin/env python3
"""
DNA Verification Simulation - Octopouce Project (Streamlit Web App)
A complete GUI application for DNA verification with immersive visualization.
"""

import streamlit as st
import time
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import os
from pathlib import Path
import threading

# Page configuration
st.set_page_config(
    page_title="DNA Verification - Octopouce Project",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Enhanced CSS for beautiful terminal-like appearance
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Roboto+Mono:wght@300;400;700&display=swap');
    
    .main {
        background: linear-gradient(135deg, #000000 0%, #0a0a0a 50%, #000000 100%);
        color: #ffffff;
    }
    
    .stApp {
        background: linear-gradient(135deg, #000000 0%, #0a0a0a 50%, #000000 100%);
    }
    
    .terminal-header {
        background: linear-gradient(45deg, #1a1a1a, #2a2a2a);
        color: #0203f7;
        padding: 25px;
        border-radius: 15px;
        font-family: 'Orbitron', monospace;
        font-size: 22px;
        font-weight: 900;
        text-align: center;
        margin-bottom: 30px;
        border: 3px solid #0203f7;
        box-shadow: 0 0 30px rgba(2, 3, 247, 0.5), inset 0 0 20px rgba(2, 3, 247, 0.1);
        text-shadow: 0 0 10px #0203f7;
        position: relative;
        overflow: hidden;
    }
    
    .terminal-header::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, transparent, rgba(2, 3, 247, 0.1), transparent);
        animation: scan 3s linear infinite;
    }
    
    @keyframes scan {
        0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
        100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
    }
    
    .terminal-output {
        background: linear-gradient(135deg, #0f0f0f, #1a1a1a);
        color: #00ff41;
        padding: 15px;
        border-radius: 10px;
        font-family: 'Roboto Mono', monospace;
        font-size: 13px;
        white-space: pre-wrap;
        border: 2px solid #333333;
        height: 400px;
        overflow-y: auto;
        box-shadow: inset 0 0 20px rgba(0, 255, 65, 0.1);
        position: relative;
        scroll-behavior: smooth;
    }
    
    .terminal-output::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: repeating-linear-gradient(
            90deg,
            transparent,
            transparent 2px,
            rgba(0, 255, 65, 0.03) 2px,
            rgba(0, 255, 65, 0.03) 4px
        );
        pointer-events: none;
    }
    
    .dna-match {
        color: #00ff41;
        font-weight: bold;
        font-size: 18px;
        text-shadow: 0 0 10px #00ff41;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { text-shadow: 0 0 10px #00ff41, 0 0 20px #00ff41; }
        to { text-shadow: 0 0 20px #00ff41, 0 0 30px #00ff41, 0 0 40px #00ff41; }
    }
    
    .alert-critical {
        color: #ff0040;
        font-weight: bold;
        font-size: 18px;
        animation: criticalBlink 0.8s linear infinite;
        text-shadow: 0 0 15px #ff0040;
        font-family: 'Orbitron', monospace;
    }
    
    @keyframes criticalBlink {
        0%, 50% { opacity: 1; text-shadow: 0 0 15px #ff0040, 0 0 25px #ff0040; }
        51%, 100% { opacity: 0.3; text-shadow: 0 0 5px #ff0040; }
    }
    
    .alert-warning {
        color: #ffaa00;
        font-weight: bold;
        font-size: 16px;
        text-shadow: 0 0 10px #ffaa00;
        font-family: 'Roboto Mono', monospace;
    }
    
    .virus-alert {
        color: #ff0040;
        font-weight: 900;
        font-size: 24px;
        text-align: center;
        animation: virusAlert 0.4s linear infinite;
        background: linear-gradient(45deg, #330000, #660000, #330000);
        padding: 20px;
        border: 3px solid #ff0040;
        border-radius: 15px;
        margin: 15px 0;
        box-shadow: 0 0 30px rgba(255, 0, 64, 0.6), inset 0 0 20px rgba(255, 0, 64, 0.2);
        font-family: 'Orbitron', monospace;
        text-shadow: 0 0 20px #ff0040;
        position: relative;
        overflow: hidden;
    }
    
    .virus-alert::before {
        content: '⚠️';
        position: absolute;
        top: 10px;
        left: 10px;
        font-size: 30px;
        animation: spin 2s linear infinite;
    }
    
    .virus-alert::after {
        content: '⚠️';
        position: absolute;
        top: 10px;
        right: 10px;
        font-size: 30px;
        animation: spin 2s linear infinite reverse;
    }
    
    @keyframes virusAlert {
        0%, 25% { opacity: 1; transform: scale(1); }
        26%, 75% { opacity: 0.7; transform: scale(1.02); }
        76%, 100% { opacity: 1; transform: scale(1); }
    }
    
    @keyframes spin {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    
    .stButton > button {
        background: linear-gradient(45deg, #0203f7, #0040ff);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 15px 30px;
        font-family: 'Orbitron', monospace;
        font-weight: bold;
        font-size: 16px;
        box-shadow: 0 0 20px rgba(2, 3, 247, 0.5);
        transition: all 0.3s ease;
        text-shadow: 0 0 10px rgba(255, 255, 255, 0.8);
    }
    
    .stButton > button:hover {
        background: linear-gradient(45deg, #0040ff, #0203f7);
        box-shadow: 0 0 30px rgba(2, 3, 247, 0.8);
        transform: translateY(-2px);
    }
    
    .stSelectbox > div > div {
        background: linear-gradient(135deg, #1a1a1a, #2a2a2a);
        color: white;
        border: 2px solid #0203f7;
        border-radius: 8px;
        font-family: 'Roboto Mono', monospace;
    }
    
    .dna-container {
        background: radial-gradient(circle, #001122 0%, #000000 70%);
        border-radius: 20px;
        padding: 20px;
        border: 2px solid #0203f7;
        box-shadow: 0 0 40px rgba(2, 3, 247, 0.3);
        margin: 20px 0;
    }
    

    
    .particle {
        position: absolute;
        width: 4px;
        height: 4px;
        background: #0203f7;
        border-radius: 50%;
        animation: float 6s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px) rotate(0deg); opacity: 0; }
        10% { opacity: 1; }
        50% { transform: translateY(-20px) rotate(180deg); opacity: 1; }
        90% { opacity: 1; }
    }
    
    .status-indicator {
        display: inline-block;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        margin-right: 8px;
        animation: pulse 2s ease-in-out infinite;
    }
    
    .status-active {
        background: #00ff41;
        box-shadow: 0 0 10px #00ff41;
    }
    
    .status-error {
        background: #ff0040;
        box-shadow: 0 0 10px #ff0040;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.7; transform: scale(1.2); }
    }
    
    /* Popup overlay styles */
    .popup-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.8);
        display: none;
        justify-content: center;
        align-items: center;
        z-index: 999999999;
        animation: fadeIn 0.5s ease-in-out;
    }
    
    .popup-content {
        background: linear-gradient(135deg, #1a0000, #330000);
        border: 3px solid #ff0040;
        border-radius: 20px;
        padding: 30px;
        max-width: 500px;
        width: 90%;
        box-shadow: 0 0 50px rgba(255, 0, 64, 0.8);
        animation: popupSlide 0.6s ease-out;
        text-align: center;
    }
    
    .popup-header {
        color: #ff0040;
        font-family: 'Orbitron', monospace;
        font-size: 24px;
        font-weight: 900;
        margin-bottom: 20px;
        text-shadow: 0 0 20px #ff0040;
        animation: criticalBlink 0.8s linear infinite;
    }
    
    .popup-body {
        margin: 20px 0;
    }
    
    .alert-item {
        color: #ffffff;
        font-family: 'Roboto Mono', monospace;
        font-size: 16px;
        margin: 10px 0;
        padding: 8px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 5px;
    }
    
    .alert-item.critical {
        color: #ff0040;
        font-weight: bold;
        background: rgba(255, 0, 64, 0.2);
        animation: criticalBlink 1s linear infinite;
    }
    
    .virus-warning {
        color: #ff0040;
        font-family: 'Orbitron', monospace;
        font-size: 20px;
        font-weight: bold;
        margin-top: 20px;
        padding: 15px;
        background: rgba(255, 0, 64, 0.2);
        border: 2px solid #ff0040;
        border-radius: 10px;
        animation: virusAlert 0.4s linear infinite;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes popupSlide {
        from { transform: translateY(-50px) scale(0.8); opacity: 0; }
        to { transform: translateY(0) scale(1); opacity: 1; }
    }
    
    /* Remove scrolling - fit everything on one page */
    .main .block-container {
        max-height: 100vh;
        overflow-y: hidden;
        padding-top: 0.5rem;
        padding-bottom: 0.5rem;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .popup-content {
            width: 95%;
            padding: 20px;
        }
        
        .popup-header {
            font-size: 20px;
        }
    }
</style>
""", unsafe_allow_html=True)

# Expected DNA sequence
EXPECTED_SEQUENCE = "ATGCGTACGTTAG"

def read_dna_file(filepath):
    """Read DNA sequence from file."""
    try:
        with open(filepath, 'r') as file:
            content = file.read().strip().upper()
            content = ''.join(content.split())
            return content
    except Exception as e:
        return None

def create_dna_helix_3d():
    """Create an enhanced 3D DNA helix visualization with CSS rotation"""
    # Enhanced parameters for smoother helix
    t = np.linspace(0, 6*np.pi, 400)
    
    # First strand with enhanced curvature
    radius = 1.2
    x1 = radius * np.cos(t)
    y1 = radius * np.sin(t)
    z1 = t * 0.8
    
    # Second strand - opposite phase with slight offset
    x2 = radius * np.cos(t + np.pi)
    y2 = radius * np.sin(t + np.pi)
    z2 = t * 0.8
    
    # Create the enhanced 3D plot
    fig = go.Figure()
    
    # Add first strand with gradient colors
    colors1 = np.linspace(0, 1, len(t))
    fig.add_trace(go.Scatter3d(
        x=x1, y=y1, z=z1,
        mode='lines+markers',
        line=dict(
            color=colors1,
            colorscale=[[0, '#0040ff'], [0.5, '#0080ff'], [1, '#00c0ff']],
            width=12
        ),
        marker=dict(
            size=6,
            color=colors1,
            colorscale=[[0, '#0040ff'], [0.5, '#0080ff'], [1, '#00c0ff']],
            opacity=0.9
        ),
        name='Adenine-Thymine Strand',
        showlegend=False
    ))
    
    # Add second strand with different gradient
    colors2 = np.linspace(0, 1, len(t))
    fig.add_trace(go.Scatter3d(
        x=x2, y=y2, z=z2,
        mode='lines+markers',
        line=dict(
            color=colors2,
            colorscale=[[0, '#ff4000'], [0.5, '#ff8000'], [1, '#ffc000']],
            width=12
        ),
        marker=dict(
            size=6,
            color=colors2,
            colorscale=[[0, '#ff4000'], [0.5, '#ff8000'], [1, '#ffc000']],
            opacity=0.9
        ),
        name='Guanine-Cytosine Strand',
        showlegend=False
    ))
    
    # Enhanced base pairs with varied colors
    base_colors = ['#00ff41', '#ff0040', '#ffaa00', '#0203f7']
    for i in range(0, len(t), 8):
        color = base_colors[i % 4]
        fig.add_trace(go.Scatter3d(
            x=[x1[i], x2[i]], y=[y1[i], y2[i]], z=[z1[i], z2[i]],
            mode='lines+markers',
            line=dict(color=color, width=5),
            marker=dict(size=8, color=color, opacity=0.8),
            showlegend=False
        ))
    
    # Add floating particles around the DNA
    np.random.seed(42)
    n_particles = 30
    particle_x = np.random.uniform(-3, 3, n_particles)
    particle_y = np.random.uniform(-3, 3, n_particles)
    particle_z = np.random.uniform(0, max(z1), n_particles)
    
    fig.add_trace(go.Scatter3d(
        x=particle_x, y=particle_y, z=particle_z,
        mode='markers',
        marker=dict(
            size=3,
            color='#0203f7',
            opacity=0.4,
            symbol='diamond'
        ),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Enhanced layout for auto-rotation
    fig.update_layout(
        title=dict(
            text="<b>🧬 DNA SEQUENCE ANALYSIS 🧬</b>",
            font=dict(size=24, color='#0203f7', family='Orbitron'),
            x=0.5
        ),
        scene=dict(
            xaxis_title="",
            yaxis_title="",
            zaxis_title="",
            bgcolor="rgba(0, 0, 0, 0)",
            xaxis=dict(
                showgrid=False,
                showticklabels=False,
                showbackground=False,
                color='#0203f7'
            ),
            yaxis=dict(
                showgrid=False,
                showticklabels=False,
                showbackground=False,
                color='#0203f7'
            ),
            zaxis=dict(
                showgrid=False,
                showticklabels=False,
                showbackground=False,
                color='#0203f7'
            ),
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.2),
                center=dict(x=0, y=0, z=0.5)
            )
        ),
        paper_bgcolor="rgba(0, 0, 0, 0)",
        plot_bgcolor="rgba(0, 0, 0, 0)",
        font=dict(color="#0203f7", family='Roboto Mono'),
        height=600,
        margin=dict(l=0, r=0, t=80, b=0),
        showlegend=False
    )
    
    return fig

def main():
    """Main Streamlit application."""
    
    # Header
    st.markdown("""
    <div class="terminal-header">
        DNA VERIFICATION SIMULATION - OCTOPOUCE PROJECT<br>
        ════════════════════════════════════════════════════════════
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    if 'analysis_started' not in st.session_state:
        st.session_state.analysis_started = False
    if 'dna_verified' not in st.session_state:
        st.session_state.dna_verified = False
    if 'show_alerts' not in st.session_state:
        st.session_state.show_alerts = False
    if 'terminal_output' not in st.session_state:
        st.session_state.terminal_output = ""
    if 'terminal_logs' not in st.session_state:
        st.session_state.terminal_logs = []
    
    # Main two-column layout
    main_col1, main_col2 = st.columns([1, 1])
    
    # Left column - File Selection and DNA Visualization
    with main_col1:
        # File upload section (moved to left column)
        st.markdown("### 🧬 Upload DNA File")
        
        uploaded_file = st.file_uploader(
            "Choose your DNA sequence file:",
            type=["txt", "fasta", "fa", "seq"],
            key="dna_file_uploader",
            help="Upload a DNA sequence file (.txt, .fasta, .fa, .seq)"
        )
        
        # Store the uploaded file content in session state
        if uploaded_file is not None:
            # Read the file content
            file_content = uploaded_file.read().decode('utf-8')
            st.session_state.uploaded_dna_content = file_content
            st.session_state.uploaded_file_name = uploaded_file.name
            
            # Show file info
            st.success(f"✅ File uploaded: {uploaded_file.name} ({len(file_content)} characters)")
        else:
            # Clear session state if no file is uploaded
            if 'uploaded_dna_content' in st.session_state:
                del st.session_state.uploaded_dna_content
            if 'uploaded_file_name' in st.session_state:
                del st.session_state.uploaded_file_name
        
        # Analysis button
        analyze_disabled = 'uploaded_dna_content' not in st.session_state
        if st.button("🔬 **ANALYZE DNA SEQUENCE**", key="analyze_btn", help="Start DNA analysis process", disabled=analyze_disabled):
            if 'uploaded_dna_content' in st.session_state:
                # Initialize session state for terminal logs
                if 'terminal_logs' not in st.session_state:
                    st.session_state.terminal_logs = []
                
                # Clear previous logs and start new analysis
                st.session_state.terminal_logs = [
                    "[SYSTEM] DNA Analysis System v2.1 Initialized",
                    "[INFO] Loading DNA sequence file: " + st.session_state.uploaded_file_name,
                    "[SCAN] Parsing nucleotide sequences..."
                ]
                
                # Initialize analysis progress tracking
                st.session_state.analysis_step = 0
                st.session_state.analysis_started = True
                st.session_state.show_dna = False
                st.session_state.show_results = False
                st.session_state.analysis_complete = False
                
                # Rerun to update the display
                st.rerun()
            else:
                st.error("Please upload a DNA file first!")
        
        # 3D DNA Visualization section
        if st.session_state.get('show_results', False):
            # Display the 3D rotating DNA visualization
            st.markdown("### 🧬 **DNA SEQUENCE ANALYSIS**")
            
            # Add loading animation and terminal messages
            loading_placeholder = st.empty()
            with loading_placeholder.container():
                st.markdown("""
                <div id="dna-loading-animation" style="
                    text-align: center;
                    padding: 50px;
                    color: #0203f7;
                    font-family: 'Roboto Mono', monospace;
                ">
                    <div style="font-size: 18px; margin-bottom: 20px;">🧬 RENDERING 3D DNA STRUCTURE...</div>
                    <div style="
                        width: 60px;
                        height: 60px;
                        border: 4px solid #333;
                        border-top: 4px solid #0203f7;
                        border-radius: 50%;
                        animation: spin 1s linear infinite;
                        margin: 0 auto 20px;
                    "></div>
                    <div style="font-size: 14px; color: #00ff41;">Initializing molecular visualization engine...</div>
                </div>
                <style>
                @keyframes spin {
                    0% { transform: rotate(0deg); }
                    100% { transform: rotate(360deg); }
                }
                </style>
                """, unsafe_allow_html=True)
            
            # Add terminal messages for 3D rendering
            if 'rendering_logs_added' not in st.session_state:
                st.session_state.terminal_logs.extend([
                    "[3D-ENGINE] Initializing molecular visualization...",
                    "[RENDER] Loading DNA helix geometry data...",
                    "[RENDER] Calculating nucleotide positions...",
                    "[3D-ENGINE] Applying rotation matrices..."
                ])
                st.session_state.rendering_logs_added = True
            
            # Create the 3D visualization
            fig = create_dna_helix_3d()
            fig.update_layout(
                height=400,
                margin=dict(l=0, r=0, t=0, b=0),
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            # Show the chart first (but keep loading animation)
            chart_container = st.empty()
            with chart_container.container():
                st.plotly_chart(fig, use_container_width=True, key="dna_3d_viz")
            
            # Add JavaScript to detect when Plotly is fully loaded and remove loading animation
            st.components.v1.html("""
            <script>
            function waitForPlotlyLoad() {
                let attempts = 0;
                const maxAttempts = 50;
                
                function checkPlotlyReady() {
                    attempts++;
                    console.log('Checking Plotly readiness, attempt:', attempts);
                    
                    // Look for Plotly plot elements
                    const plotlyElements = document.querySelectorAll('.js-plotly-plot');
                    const streamlitElements = parent.document.querySelectorAll('.js-plotly-plot');
                    
                    if (plotlyElements.length > 0 || streamlitElements.length > 0) {
                        console.log('Plotly elements found, waiting for full render...');
                        
                        // Wait additional time for full rendering
                        setTimeout(() => {
                            console.log('3D DNA visualization fully loaded, removing loading animation');
                            
                            // Signal to parent window that Plotly is ready
                            if (parent && parent.postMessage) {
                                parent.postMessage({type: 'plotly_ready'}, '*');
                            }
                            
                            // Try to hide loading animation in parent document
                            try {
                                const loadingElements = parent.document.querySelectorAll('[data-testid="stMarkdown"]');
                                loadingElements.forEach(el => {
                                    if (el.innerHTML.includes('RENDERING 3D DNA STRUCTURE')) {
                                        el.style.display = 'none';
                                    }
                                });
                            } catch (e) {
                                console.log('Could not access parent document:', e);
                            }
                        }, 2000); // Wait 2 seconds after Plotly elements are found
                        
                    } else if (attempts < maxAttempts) {
                        setTimeout(checkPlotlyReady, 200);
                    } else {
                        console.log('Max attempts reached, removing loading animation anyway');
                        if (parent && parent.postMessage) {
                            parent.postMessage({type: 'plotly_ready'}, '*');
                        }
                    }
                }
                
                // Start checking immediately
                checkPlotlyReady();
            }
            
            // Start the process
            waitForPlotlyLoad();
            </script>
            """, height=0)
            
            # Add persistent rendering status (will be hidden by JavaScript when ready)
            st.markdown("""
            <div style="
                text-align: center;
                padding: 10px;
                margin-bottom: 10px;
                background: linear-gradient(45deg, #001122, #002244);
                border: 1px solid #0203f7;
                border-radius: 8px;
                color: #00ff41;
                font-family: 'Roboto Mono', monospace;
                font-size: 12px;
            ">
                🔄 3D DNA HELIX RENDERING IN PROGRESS... Please wait for full interactivity
            </div>
            """, unsafe_allow_html=True)
            
            # Add JavaScript message listener to handle Plotly ready signal
            st.components.v1.html("""
            <script>
            // Listen for messages from the Plotly detection script
            window.addEventListener('message', function(event) {
                if (event.data && event.data.type === 'plotly_ready') {
                    console.log('Received Plotly ready signal, removing loading animation');
                    
                    // Find and hide loading animation by ID (most reliable)
                    try {
                        const loadingById = parent.document.getElementById('dna-loading-animation');
                        if (loadingById) {
                            console.log('Found loading animation by ID, hiding it');
                            loadingById.style.transition = 'opacity 0.5s ease-out';
                            loadingById.style.opacity = '0';
                            setTimeout(() => {
                                loadingById.style.display = 'none';
                            }, 500);
                            return; // Exit early if found by ID
                        }
                    } catch (e) {
                        console.log('Could not access parent document by ID:', e);
                    }
                    
                    // Fallback: Find by content
                    const loadingElements = document.querySelectorAll('[data-testid="stMarkdown"]');
                    loadingElements.forEach(el => {
                        if (el.innerHTML.includes('RENDERING 3D DNA STRUCTURE')) {
                            el.style.transition = 'opacity 0.5s ease-out';
                            el.style.opacity = '0';
                            setTimeout(() => {
                                el.style.display = 'none';
                            }, 500);
                        }
                    });
                    
                    // Also try parent document containers
                    try {
                        const containers = parent.document.querySelectorAll('.element-container');
                        containers.forEach(container => {
                            if (container.innerHTML.includes('RENDERING 3D DNA STRUCTURE')) {
                                container.style.transition = 'opacity 0.5s ease-out';
                                container.style.opacity = '0';
                                setTimeout(() => {
                                    container.style.display = 'none';
                                }, 500);
                            }
                        });
                    } catch (e) {
                        console.log('Could not access parent containers:', e);
                    }
                }
            });
            
            // Fallback: Remove loading animation after 8 seconds regardless
            setTimeout(() => {
                console.log('Fallback: Removing loading animation after timeout');
                
                // Try by ID first (most reliable)
                try {
                    const loadingById = document.getElementById('dna-loading-animation');
                    if (loadingById) {
                        console.log('Fallback found loading animation by ID');
                        loadingById.style.transition = 'opacity 0.5s ease-out';
                        loadingById.style.opacity = '0';
                        setTimeout(() => {
                            loadingById.style.display = 'none';
                        }, 500);
                        return;
                    }
                } catch (e) {
                    console.log('Could not find by ID in fallback:', e);
                }
                
                // Fallback methods
                const loadingElements = document.querySelectorAll('[data-testid="stMarkdown"]');
                loadingElements.forEach(el => {
                    if (el.innerHTML.includes('RENDERING 3D DNA STRUCTURE')) {
                        el.style.transition = 'opacity 0.5s ease-out';
                        el.style.opacity = '0';
                        setTimeout(() => {
                            el.style.display = 'none';
                        }, 500);
                    }
                });
                
                try {
                    const containers = document.querySelectorAll('.element-container');
                    containers.forEach(container => {
                        if (container.innerHTML.includes('RENDERING 3D DNA STRUCTURE')) {
                            container.style.transition = 'opacity 0.5s ease-out';
                            container.style.opacity = '0';
                            setTimeout(() => {
                                container.style.display = 'none';
                            }, 500);
                        }
                    });
                } catch (e) {
                    console.log('Could not access containers in fallback:', e);
                }
            }, 8000);
            </script>
            """, height=0)
            
            # Add a simple JavaScript approach to hide loading after chart renders
            st.components.v1.html(f"""
            <script>
            // Simple approach: wait for chart to be fully rendered, then hide loading
            setTimeout(() => {{
                console.log('Attempting to hide loading animation after 4 seconds');
                
                // Try multiple methods to find and hide the loading animation
                const methods = [
                    () => {{
                        const loadingById = parent.document.getElementById('dna-loading-animation');
                        if (loadingById) {{
                            console.log('Method 1: Found by ID, hiding');
                            loadingById.parentElement.style.display = 'none';
                            return true;
                        }}
                        return false;
                    }},
                    () => {{
                        const elements = parent.document.querySelectorAll('div');
                        for (let el of elements) {{
                            if (el.innerHTML && el.innerHTML.includes('RENDERING 3D DNA STRUCTURE')) {{
                                console.log('Method 2: Found by content, hiding');
                                el.style.display = 'none';
                                return true;
                            }}
                        }}
                        return false;
                    }}
                ];
                
                for (let method of methods) {{
                    if (method()) break;
                }}
            }}, 4000); // Wait 4 seconds for chart to render
            </script>
            """, height=0)
            
            # Add rendering status to terminal
            if 'rendering_status_added' not in st.session_state:
                st.session_state.terminal_logs.extend([
                    "[3D-ENGINE] DNA visualization loaded, finalizing render...",
                    "[RENDER] Applying textures and lighting effects...",
                    "[SYSTEM] 3D helix may take additional moments for full interactivity"
                ])
                st.session_state.rendering_status_added = True
            
            # Add completion message to terminal
            if 'rendering_complete_added' not in st.session_state:
                st.session_state.terminal_logs.append("[3D-ENGINE] DNA visualization rendered successfully ✓")
                st.session_state.rendering_complete_added = True
            
            # JavaScript camera rotation for continuous animation
            st.components.v1.html("""
            <script>
            function startCameraRotation() {
                setTimeout(() => {
                    const plotDiv = document.querySelector('.js-plotly-plot');
                    if (plotDiv && plotDiv.layout) {
                        let angle = 0;
                        
                        function rotateDNA() {
                            angle += 2; // Increment angle
                            if (angle >= 360) angle = 0;
                            
                            const radians = angle * Math.PI / 180;
                            const radius = 2.5;
                            
                            const camera = {
                                eye: {
                                    x: radius * Math.cos(radians),
                                    y: radius * Math.sin(radians),
                                    z: 1.2
                                },
                                center: {x: 0, y: 0, z: 0.5}
                            };
                            
                            Plotly.relayout(plotDiv, {'scene.camera': camera});
                            
                            // Continue rotation
                            setTimeout(rotateDNA, 50);
                        }
                        
                        rotateDNA();
                    } else {
                        startCameraRotation(); // Retry if plot not ready
                    }
                }, 1000);
            }
            startCameraRotation();
            </script>
            """, height=0)
            
            # Add more terminal logs after 1 second
            if len(st.session_state.terminal_logs) == 6:
                time.sleep(1)
                st.session_state.terminal_logs.extend([
                    "[DONE] DNA helix structure loaded successfully",
                    "[SCAN] Analyzing molecular composition...",
                    "[WARN] Detecting anomalous patterns...",
                    "[ALERT] Potential biological hazard identified!"
                ])
            
            # Wait 2 more seconds for dramatic effect
            time.sleep(2)
            
            # Add dramatic final terminal logs
            st.session_state.terminal_logs.extend([
                "[CRITICAL] ✓ DNA MATCH CONFIRMED!",
                "[WARNING] ⚠️ WARNING: DNA SEQUENCE SHOWS SIGNS OF LIFE!",
                "[CRITICAL] 🚨 CRITICAL: ORGANISM IS AWAKENING!",
                "[EMERGENCY] 💀 THE DNA IS ALIVE! INITIATING EMERGENCY PROTOCOLS!",
                "[ALARM] 🔴 BIOHAZARD LEVEL: MAXIMUM",
                "[SYSTEM] 🚨 CONTAINMENT BREACH IMMINENT!",
                "[ALERT] 💥 ALL PERSONNEL EVACUATE IMMEDIATELY!"
            ])
            

    
    # Right column - Analysis Results and Controls
    with main_col2:
        st.markdown("### 🖥️ **SYSTEM TERMINAL**")
        
        # Terminal container with logs and auto-scroll
        with st.container():
            if 'terminal_logs' in st.session_state and st.session_state.terminal_logs:
                # Build terminal HTML with logs
                terminal_html = "<div class='terminal-output' id='terminal-container'>\n"
                for log in st.session_state.terminal_logs:
                    if "[SYSTEM]" in log or "[INFO]" in log:
                        terminal_html += f"<div style='color: #00ff41;'>{log}</div>\n"
                    elif "[SCAN]" in log or "[PROC]" in log or "[REND]" in log or "[ANIM]" in log or "[DONE]" in log:
                        terminal_html += f"<div style='color: #0203f7;'>{log}</div>\n"
                    elif "[WARN]" in log:
                        terminal_html += f"<div style='color: #ffaa00;'>{log}</div>\n"
                    elif "[ALERT]" in log or "[CRITICAL]" in log or "[WARNING]" in log or "[EMERGENCY]" in log or "[ALARM]" in log:
                        terminal_html += f"<div style='color: #ff0040; font-weight: bold; animation: criticalBlink 0.8s linear infinite;'>{log}</div>\n"
                    elif "[3D-ENGINE]" in log or "[RENDER]" in log:
                        terminal_html += f"<div style='color: #00ffff;'>{log}</div>\n"
                    else:
                        terminal_html += f"<div style='color: #ffffff;'>{log}</div>\n"
                terminal_html += "</div>\n"
                
                # Combine HTML content and JavaScript in single component
                timestamp = int(time.time() * 1000)
                st.components.v1.html(f"""
                <style>
                .terminal-output {{
                    background: linear-gradient(135deg, #0f0f0f, #1a1a1a);
                    color: #00ff41;
                    padding: 15px;
                    border-radius: 10px;
                    font-family: 'Roboto Mono', monospace;
                    font-size: 13px;
                    white-space: pre-wrap;
                    border: 2px solid #333333;
                    height: 400px;
                    overflow-y: auto;
                    box-shadow: inset 0 0 20px rgba(0, 255, 65, 0.1);
                    position: relative;
                    scroll-behavior: smooth;
                }}
                @keyframes criticalBlink {{
                    0%, 50% {{ opacity: 1; text-shadow: 0 0 15px #ff0040, 0 0 25px #ff0040; }}
                    51%, 100% {{ opacity: 0.3; text-shadow: 0 0 5px #ff0040; }}
                }}
                </style>
                {terminal_html}
                <script>
                // Auto-scroll to bottom after content loads
                setTimeout(function() {{
                    const terminal = document.getElementById('terminal-container');
                    if (terminal) {{
                        terminal.scrollTop = terminal.scrollHeight;
                        console.log('Terminal auto-scrolled to bottom');
                    }}
                }}, 100);
                </script>
                """, height=450)
            else:
                st.components.v1.html("""
                <style>
                .terminal-output {
                    background: linear-gradient(135deg, #0f0f0f, #1a1a1a);
                    color: #00ff41;
                    padding: 15px;
                    border-radius: 10px;
                    font-family: 'Roboto Mono', monospace;
                    font-size: 13px;
                    white-space: pre-wrap;
                    border: 2px solid #333333;
                    height: 400px;
                    overflow-y: auto;
                    box-shadow: inset 0 0 20px rgba(0, 255, 65, 0.1);
                    position: relative;
                    scroll-behavior: smooth;
                }
                </style>
                <div class='terminal-output' id='terminal-container'>
                    <div style='color: #666666;'>System ready. Click 'ANALYZE DNA SEQUENCE' to begin...</div>
                </div>
                """, height=450)
        
        # File selection section has been moved to the left column
        
        # Progressive analysis updates
        if st.session_state.get('analysis_started', False) and not st.session_state.get('analysis_complete', False):
            step = st.session_state.get('analysis_step', 0)
            
            # Step 1: Initial processing
            if step == 0:
                time.sleep(0.8)
                st.session_state.terminal_logs.extend([
                    "[PROC] Generating 3D molecular structure...",
                    "[REND] Initializing DNA helix visualization..."
                ])
                st.session_state.analysis_step = 1
                st.rerun()
            
            # Step 2: Start 3D rendering
            elif step == 1:
                time.sleep(1.0)
                st.session_state.terminal_logs.extend([
                    "[ANIM] Starting auto-rotation sequence...",
                    "[3D-ENGINE] Initializing molecular visualization..."
                ])
                st.session_state.analysis_step = 2
                st.session_state.show_dna = True
                st.rerun()
            
            # Step 3: DNA reconstruction
            elif step == 2:
                time.sleep(1.2)
                st.session_state.terminal_logs.extend([
                    "[RENDER] Loading DNA helix geometry data...",
                    "[RENDER] Calculating nucleotide positions...",
                    "[3D-ENGINE] Applying rotation matrices..."
                ])
                st.session_state.analysis_step = 3
                st.rerun()
            
            # Step 4: Analysis completion
            elif step == 3:
                time.sleep(1.5)
                st.session_state.terminal_logs.extend([
                    "[DONE] DNA helix structure loaded successfully",
                    "[SCAN] Analyzing molecular composition...",
                    "[WARN] Detecting anomalous patterns..."
                ])
                st.session_state.analysis_step = 4
                st.session_state.show_results = True
                st.rerun()
            
            # Step 5: Critical findings
            elif step == 4:
                time.sleep(1.8)
                st.session_state.terminal_logs.extend([
                    "[ALERT] Potential biological hazard identified!",
                    "[CRITICAL] ✓ DNA MATCH CONFIRMED!",
                    "[WARNING] ⚠️ WARNING: DNA SEQUENCE SHOWS SIGNS OF LIFE!"
                ])
                st.session_state.analysis_step = 5
                st.rerun()
            
            # Step 6: Emergency protocols
            elif step == 5:
                time.sleep(2.0)
                st.session_state.terminal_logs.extend([
                    "[CRITICAL] 🚨 CRITICAL: ORGANISM IS AWAKENING!",
                    "[EMERGENCY] 💀 THE DNA IS ALIVE! INITIATING EMERGENCY PROTOCOLS!",
                    "[ALARM] 🔴 BIOHAZARD LEVEL: MAXIMUM",
                    "[SYSTEM] 🚨 CONTAINMENT BREACH IMMINENT!",
                    "[ALERT] 💥 ALL PERSONNEL EVACUATE IMMEDIATELY!"
                ])
                st.session_state.analysis_step = 6
                st.session_state.analysis_complete = True
                st.session_state.show_alerts = True
                st.rerun()
        
        if st.session_state.get('show_results', False):
            st.markdown("### 📊 **ANALYSIS RESULTS**")
            
            # Display molecular metrics
            col1, col2 = st.columns(2)
            with col1:
                st.metric("🧬 **Base Pairs**", "1,247", "+23")
                st.metric("⚡ **Helical Turns**", "124.7", "+2.1")
            with col2:
                st.metric("🔬 **Resolution**", "2.1 Å", "High")
                st.metric("🧬 **GC Content**", "42.3%", "+1.2%")
    
        # Show additional system status in right column if analysis is complete
        if st.session_state.get('show_results', False):
            st.markdown("---")
            st.markdown("### 🔒 **SYSTEM STATUS**")
            
            # Display system status indicators
            col1, col2 = st.columns(2)
            with col1:
                st.metric("🛡️ **Security Level**", "MAXIMUM", "🔴")
                st.metric("⚠️ **Threat Status**", "ACTIVE", "🚨")
            with col2:
                st.metric("🔬 **Scan Progress**", "100%", "✅")
                st.metric("🧬 **Match Confidence**", "99.7%", "🎯")

    # Biohazard popups and alarm sounds (triggered when show_alerts is True)
    if st.session_state.get('show_alerts', False):
        # Inject popup HTML directly into the main page
        st.markdown("""
        <div id="biohazard-overlay" style="
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            background: rgba(255, 0, 0, 0.8);
            z-index: 999999999;
            display: flex;
            justify-content: center;
            align-items: center;
            animation: screenFlash 0.5s infinite;
        ">
            <div style="
                background: linear-gradient(135deg, #330000, #660000);
                border: 5px solid #ffff00;
                border-radius: 20px;
                padding: 40px;
                text-align: center;
                font-family: 'Orbitron', monospace;
                font-weight: bold;
                color: #ffff00;
                box-shadow: 0 0 50px rgba(255, 0, 0, 0.8);
                animation: pulse 0.3s infinite alternate, shake 0.1s infinite;
                min-width: 500px;
            ">
                <div style="font-size: 32px; margin-bottom: 20px;">☢️ BIOHAZARD DETECTED ☢️</div>
                <div style="font-size: 24px; color: #ff0000; margin: 15px 0;">🚨 DNA MATCH CONFIRMED 🚨</div>
                <div style="font-size: 18px; margin: 10px 0;">⚠️ CONTAINMENT BREACH IMMINENT ⚠️</div>
                <div style="font-size: 20px; color: #ffff00; margin-top: 20px;">💀 THE DNA IS ALIVE! 💀</div>
            </div>
        </div>
        
        <style>
            @keyframes screenFlash {
                0%, 50% { background: rgba(255, 0, 0, 0.8); }
                51%, 100% { background: rgba(0, 0, 0, 0.9); }
            }
            @keyframes pulse {
                from { transform: scale(1); }
                to { transform: scale(1.05); }
            }
            @keyframes shake {
                0%, 100% { transform: translateX(0); }
                25% { transform: translateX(-5px); }
                75% { transform: translateX(5px); }
            }
        </style>
        """, unsafe_allow_html=True)
        
        # Add alarm sound using components
        import streamlit.components.v1 as components
        components.html("""
        <script>
            // Create alarm sound
            const audioContext = new (window.AudioContext || window.webkitAudioContext)();
            let isPlaying = false;
            
            function playAlarm() {
                if (isPlaying) return;
                isPlaying = true;
                
                function beep(frequency, duration) {
                    const oscillator = audioContext.createOscillator();
                    const gainNode = audioContext.createGain();
                    
                    oscillator.connect(gainNode);
                    gainNode.connect(audioContext.destination);
                    
                    oscillator.frequency.value = frequency;
                    oscillator.type = 'square';
                    
                    gainNode.gain.setValueAtTime(0.3, audioContext.currentTime);
                    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + duration);
                    
                    oscillator.start(audioContext.currentTime);
                    oscillator.stop(audioContext.currentTime + duration);
                }
                
                // Play continuous alarm for 20 seconds
                let alarmCount = 0;
                const alarmInterval = setInterval(() => {
                    beep(800, 0.2);
                    setTimeout(() => beep(400, 0.2), 200);
                    alarmCount++;
                    if (alarmCount >= 50) {
                        clearInterval(alarmInterval);
                        isPlaying = false;
                    }
                }, 400);
            }
            
            // Start alarm immediately
            setTimeout(playAlarm, 100);
        </script>
        """, height=0)

if __name__ == "__main__":
    main()