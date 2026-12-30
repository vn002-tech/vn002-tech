#!/usr/bin/env python3
"""
update_readme.py
Programmatic generator for vn002-tech GitHub Profile README,
with network engineering focus and generated SVG assets.
"""

from pathlib import Path
import time

CACHE_KEY = int(time.time())


def generate_network_banner() -> str:
    """
    Generates an executive Deep Navy Slate & Warm Champagne Gold SVG banner
    with 100% high contrast on GitHub Dark Mode.
    """
    return """<svg width="1200" height="310" viewBox="0 0 1200 310" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Background Gradient: Deep Executive Navy Slate -->
    <linearGradient id="navy-card-bg" x1="0" y1="0" x2="1200" y2="310" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#090F1D"/>
      <stop offset="40%" stop-color="#0F172A"/>
      <stop offset="80%" stop-color="#141E33"/>
      <stop offset="100%" stop-color="#080D18"/>
    </linearGradient>

    <!-- Diagonal Geometric Layer Gradients: Deep Marine & Champagne Gold -->
    <linearGradient id="ribbon-marine-1" x1="0" y1="0" x2="600" y2="310" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1E293B" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#0F172A" stop-opacity="0.95"/>
    </linearGradient>

    <linearGradient id="ribbon-gold-main" x1="280" y1="0" x2="520" y2="310" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FDE68A"/>
      <stop offset="35%" stop-color="#F59E0B"/>
      <stop offset="70%" stop-color="#D97706"/>
      <stop offset="100%" stop-color="#78350F"/>
    </linearGradient>

    <linearGradient id="ribbon-glacier-thin" x1="150" y1="0" x2="450" y2="310" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="#0284C7" stop-opacity="0.1"/>
    </linearGradient>

    <linearGradient id="ribbon-marine-right" x1="750" y1="0" x2="1200" y2="310" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1E293B" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="#0F172A" stop-opacity="0.8"/>
    </linearGradient>

    <!-- Ambient Gold Glow -->
    <radialGradient id="gold-core-ambient" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#F59E0B" stop-opacity="0"/>
    </radialGradient>

    <filter id="gold-glow-filter" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>

    <filter id="ribbon-drop-shadow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="-5" dy="8" stdDeviation="7" flood-color="#000000" flood-opacity="0.8"/>
    </filter>
  </defs>

  <style>
    .font-title { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
    .font-mono { font-family: 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }

    @keyframes pulse-gold-core {
      0%, 100% { transform: scale(1); opacity: 0.9; filter: drop-shadow(0 0 4px #F59E0B); }
      50% { transform: scale(1.18); opacity: 1; filter: drop-shadow(0 0 12px #FBBF24); }
    }

    @keyframes flow-gold-data {
      0% { stroke-dashoffset: 24; }
      100% { stroke-dashoffset: 0; }
    }

    @keyframes orbit-rotate-gold {
      0% { transform: rotate(0deg); }
      100% { transform: rotate(360deg); }
    }

    @keyframes radar-ping-gold {
      0% { r: 3.5px; opacity: 1; }
      75%, 100% { r: 8px; opacity: 0; }
    }

    .anim-gold-pulse {
      transform-origin: 180px 155px;
      animation: pulse-gold-core 2.8s ease-in-out infinite;
    }

    .anim-gold-flow {
      stroke-dasharray: 5 4;
      animation: flow-gold-data 1.3s linear infinite;
    }

    .anim-gold-orbit {
      transform-origin: 180px 155px;
      animation: orbit-rotate-gold 14s linear infinite;
    }

    .anim-radar {
      animation: radar-ping-gold 2s cubic-bezier(0, 0, 0.2, 1) infinite;
    }
  </style>

  <!-- Container Base Box: Deep Navy Slate with Micro Border -->
  <rect x="2" y="2" width="1196" height="306" rx="16" fill="url(#navy-card-bg)" stroke="#1E293B" stroke-width="1.6"/>

  <!-- ================= LUXURY GEOMETRIC LAYERED RIBBONS ================= -->
  <!-- Layer 1: Marine Slate Band -->
  <polygon points="240,0 370,0 100,310 0,310 0,260 210,0" fill="url(#ribbon-marine-1)"/>

  <!-- Layer 2: Main Champagne Gold Cross Band -->
  <polygon points="430,0 535,0 230,310 125,310" fill="url(#ribbon-gold-main)" filter="url(#ribbon-drop-shadow)"/>
  <!-- Highlight Edge Lines -->
  <line x1="430" y1="0" x2="125" y2="310" stroke="#FEF3C7" stroke-width="1.2" opacity="0.8"/>
  <line x1="535" y1="0" x2="230" y2="310" stroke="#FDE68A" stroke-width="0.8" opacity="0.4"/>

  <!-- Layer 3: Thin Glacier Accent Ribbon -->
  <polygon points="80,0 125,0 355,310 310,310" fill="url(#ribbon-glacier-thin)"/>

  <!-- Layer 4: Right Wing Marine Facet -->
  <polygon points="840,0 1200,0 1200,240 960,310 800,310" fill="url(#ribbon-marine-right)"/>
  <line x1="840" y1="0" x2="1200" y2="240" stroke="#38BDF8" stroke-width="0.8" opacity="0.3"/>

  <!-- ================= LEFT: BESPOKE CHAMPAGNE GOLD & GLACIER NEURAL LATTICE ================= -->
  <circle cx="180" cy="155" r="135" fill="url(#gold-core-ambient)"/>

  <g id="neural-lattice">
    <!-- Synapses (Input -> Hidden 1) -->
    <line x1="45" y1="95" x2="105" y2="75" stroke="#475569" stroke-width="1.5" class="anim-gold-flow"/>
    <line x1="45" y1="95" x2="105" y2="125" stroke="#334155" stroke-width="1.2"/>
    <line x1="30" y1="155" x2="105" y2="125" stroke="#F59E0B" stroke-width="1.8" class="anim-gold-flow"/>
    <line x1="30" y1="155" x2="105" y2="185" stroke="#F59E0B" stroke-width="1.8" class="anim-gold-flow"/>
    <line x1="45" y1="215" x2="105" y2="185" stroke="#334155" stroke-width="1.2"/>
    <line x1="45" y1="215" x2="105" y2="235" stroke="#475569" stroke-width="1.5" class="anim-gold-flow"/>

    <!-- Synapses (Hidden 1 -> Central Core) -->
    <line x1="105" y1="75" x2="180" y2="155" stroke="#D97706" stroke-width="1.8" opacity="0.9" class="anim-gold-flow"/>
    <line x1="105" y1="125" x2="180" y2="155" stroke="#FBBF24" stroke-width="2.4" class="anim-gold-flow" filter="url(#gold-glow-filter)"/>
    <line x1="105" y1="185" x2="180" y2="155" stroke="#FBBF24" stroke-width="2.4" class="anim-gold-flow" filter="url(#gold-glow-filter)"/>
    <line x1="105" y1="235" x2="180" y2="155" stroke="#D97706" stroke-width="1.8" opacity="0.9" class="anim-gold-flow"/>

    <!-- Synapses (Core -> Hidden 2) -->
    <line x1="180" y1="155" x2="255" y2="85" stroke="#D97706" stroke-width="1.8" opacity="0.9" class="anim-gold-flow"/>
    <line x1="180" y1="155" x2="255" y2="155" stroke="#FBBF24" stroke-width="2.6" class="anim-gold-flow" filter="url(#gold-glow-filter)"/>
    <line x1="180" y1="155" x2="255" y2="225" stroke="#D97706" stroke-width="1.8" opacity="0.9" class="anim-gold-flow"/>

    <!-- Synapses (Hidden 2 -> Output) -->
    <line x1="255" y1="85" x2="315" y2="115" stroke="#475569" stroke-width="1.5" class="anim-gold-flow"/>
    <line x1="255" y1="155" x2="315" y2="115" stroke="#F59E0B" stroke-width="1.5"/>
    <line x1="255" y1="155" x2="315" y2="195" stroke="#F59E0B" stroke-width="1.5"/>
    <line x1="255" y1="225" x2="315" y2="195" stroke="#475569" stroke-width="1.5" class="anim-gold-flow"/>

    <!-- Tier 1 Nodes -->
    <circle cx="45" cy="95" r="5" fill="#1E293B" stroke="#64748B" stroke-width="2"/>
    <circle cx="30" cy="155" r="6" fill="#1E293B" stroke="#F59E0B" stroke-width="2.2"/>
    <circle cx="45" cy="215" r="5" fill="#1E293B" stroke="#64748B" stroke-width="2"/>

    <!-- Tier 2 Nodes -->
    <circle cx="105" cy="75" r="5.5" fill="#0F172A" stroke="#F59E0B" stroke-width="2"/>
    <circle cx="105" cy="125" r="6.5" fill="#0F172A" stroke="#FBBF24" stroke-width="2.4" filter="url(#gold-glow-filter)"/>
    <circle cx="105" cy="185" r="6.5" fill="#0F172A" stroke="#FBBF24" stroke-width="2.4" filter="url(#gold-glow-filter)"/>
    <circle cx="105" cy="235" r="5.5" fill="#0F172A" stroke="#F59E0B" stroke-width="2"/>

    <!-- Central Quantum Core -->
    <g class="anim-gold-orbit">
      <circle cx="180" cy="155" r="26" fill="none" stroke="#FBBF24" stroke-width="1.2" stroke-dasharray="5 7" opacity="0.8"/>
      <circle cx="180" cy="129" r="3" fill="#FDE68A"/>
      <circle cx="180" cy="181" r="3" fill="#F59E0B"/>
    </g>
    <circle cx="180" cy="155" r="14" fill="#3B1D04" stroke="#FBBF24" stroke-width="2.8" class="anim-gold-pulse" filter="url(#gold-glow-filter)"/>
    <circle cx="180" cy="155" r="5" fill="#FFFFFF"/>

    <!-- Tier 3 Nodes -->
    <circle cx="255" cy="85" r="5.5" fill="#0F172A" stroke="#F59E0B" stroke-width="2"/>
    <circle cx="255" cy="155" r="7" fill="#0F172A" stroke="#FBBF24" stroke-width="2.4" filter="url(#gold-glow-filter)"/>
    <circle cx="255" cy="225" r="5.5" fill="#0F172A" stroke="#F59E0B" stroke-width="2"/>

    <!-- Tier 4 Output Nodes -->
    <circle cx="315" cy="115" r="5.5" fill="#1E293B" stroke="#64748B" stroke-width="2"/>
    <circle cx="315" cy="195" r="5.5" fill="#1E293B" stroke="#64748B" stroke-width="2"/>
  </g>

  <!-- Vertical Divider -->
  <line x1="360" y1="30" x2="360" y2="280" stroke="#1E293B" stroke-width="1.5"/>

  <!-- ================= RIGHT: IDENTITY & EXECUTIVE CARD CONTENT ================= -->
  <!-- Top Status Badge with Radar Ping -->
  <rect x="390" y="32" width="265" height="26" rx="13" fill="#1E293B" stroke="#0284C7" stroke-width="1.2"/>
  <circle cx="407" cy="45" r="3.5" fill="#38BDF8"/>
  <circle cx="407" cy="45" r="3.5" fill="#7DD3FC" class="anim-radar"/>
  <text x="421" y="49" fill="#E0F2FE" class="font-mono" font-size="10.5" font-weight="700" letter-spacing="1.2">NETWORK ENGINEERING</text>

  <!-- Name & Identifier -->
  <text x="390" y="104" fill="#FFFFFF" class="font-title" font-size="42" font-weight="800" letter-spacing="2">VAN</text>
  <rect x="505" y="80" width="112" height="28" rx="7" fill="#1E293B" stroke="#F59E0B" stroke-width="1.2"/>
  <text x="561" y="98" fill="#FDE68A" class="font-mono" font-size="12.5" font-weight="700" text-anchor="middle">vn002-tech</text>

  <!-- Primary Role -->
  <text x="390" y="138" fill="#F8FAFC" class="font-title" font-size="18.5" font-weight="700" letter-spacing="1.5">NETWORK ENGINEER</text>
  <text x="390" y="162" fill="#94A3B8" class="font-title" font-size="13.5" font-weight="500">Network Engineering · Routing &amp; Switching · Automation &amp; Monitoring</text>

  <!-- Tech Stack Pills (Deep Marine Slate) -->
  <g transform="translate(390, 184)">
    <rect x="0" y="0" width="72" height="25" rx="6" fill="#1E293B" stroke="#334155" stroke-width="1"/>
    <text x="36" y="17" fill="#F1F5F9" class="font-mono" font-size="11" font-weight="600" text-anchor="middle">Cisco</text>

    <rect x="80" y="0" width="80" height="25" rx="6" fill="#1E293B" stroke="#334155" stroke-width="1"/>
    <text x="120" y="17" fill="#F1F5F9" class="font-mono" font-size="11" font-weight="600" text-anchor="middle">OSPF</text>

    <rect x="168" y="0" width="102" height="25" rx="6" fill="#1E293B" stroke="#334155" stroke-width="1"/>
    <text x="219" y="17" fill="#F1F5F9" class="font-mono" font-size="11" font-weight="600" text-anchor="middle">Ansible</text>

    <rect x="278" y="0" width="76" height="25" rx="6" fill="#1E293B" stroke="#334155" stroke-width="1"/>
    <text x="316" y="17" fill="#F1F5F9" class="font-mono" font-size="11" font-weight="600" text-anchor="middle">Wireshark</text>

    <rect x="362" y="0" width="96" height="25" rx="6" fill="#1E293B" stroke="#334155" stroke-width="1"/>
    <text x="410" y="17" fill="#F1F5F9" class="font-mono" font-size="11" font-weight="600" text-anchor="middle">Grafana</text>

    <rect x="466" y="0" width="72" height="25" rx="6" fill="#1E293B" stroke="#334155" stroke-width="1"/>
    <text x="502" y="17" fill="#F1F5F9" class="font-mono" font-size="11" font-weight="600" text-anchor="middle">Docker</text>
  </g>

  <!-- Horizontal Divider -->
  <line x1="390" y1="226" x2="1150" y2="226" stroke="#1E293B" stroke-width="1"/>

  <!-- Social & Contact Badges -->
  <g transform="translate(390, 240)">
    <rect x="0" y="0" width="170" height="34" rx="7" fill="#1E293B" stroke="#334155" stroke-width="1"/>
    <path d="M18 17C18 12.58 21.58 9 26 9C30.42 9 34 12.58 34 17C34 20.54 31.7 23.54 28.52 24.6C28.12 24.67 27.97 24.43 27.97 24.21C27.97 24.02 27.98 23.36 27.98 22.56C25.75 23.05 25.28 21.61 25.28 21.61C24.92 20.69 24.39 20.45 24.39 20.45C23.66 19.95 24.45 19.96 24.45 19.96C25.26 20.02 25.68 20.79 25.68 20.79C26.4 22.02 27.56 21.67 28.02 21.46C28.09 20.94 28.3 20.58 28.53 20.38C26.75 20.18 24.88 19.49 24.88 16.42C24.88 15.55 25.19 14.83 25.7 14.27C25.62 14.07 25.35 13.25 25.78 12.16C25.78 12.16 26.45 11.95 27.97 12.98C28.61 12.8 29.29 12.71 29.97 12.71C30.65 12.71 31.33 12.8 31.97 12.98C33.49 11.95 34.16 12.16 34.16 12.16C34.59 13.25 34.32 14.07 34.24 14.27C34.75 14.83 35.06 15.55 35.06 16.42C35.06 19.5 33.18 20.18 31.4 20.37C31.69 20.62 31.95 21.11 31.95 21.87C31.95 22.96 31.94 23.84 31.94 24.21C31.94 24.43 31.79 24.68 31.38 24.6C28.2 23.53 25.9 20.53 25.9 17H18Z" fill="#F59E0B" transform="translate(-8, -3) scale(0.85)"/>
    <text x="40" y="21" fill="#F8FAFC" class="font-mono" font-size="12" font-weight="600">vn002-tech</text>

    <rect x="180" y="0" width="130" height="34" rx="7" fill="#1E293B" stroke="#334155" stroke-width="1"/>
    <rect x="194" y="9" width="16" height="16" rx="3.5" fill="#0A66C2"/>
    <text x="202" y="21" fill="#FFFFFF" class="font-title" font-size="10" font-weight="800" text-anchor="middle">in</text>
    <text x="218" y="21" fill="#F8FAFC" class="font-title" font-size="12" font-weight="600">LinkedIn</text>

    <rect x="320" y="0" width="255" height="34" rx="7" fill="#1E293B" stroke="#334155" stroke-width="1"/>
    <path d="M335 11H349C350.1 11 351 11.9 351 13V21C351 22.1 350.1 23 349 23H335C333.9 23 333 22.1 333 21V13C333 11.9 333.9 11 335 11Z" stroke="#F59E0B" stroke-width="1.3" fill="none"/>
    <path d="M333 13L342 18L351 13" stroke="#F59E0B" stroke-width="1.3" fill="none"/>
    <text x="360" y="21" fill="#F8FAFC" class="font-mono" font-size="11.5" font-weight="500">wahidivansaputra@gmail.com</text>
  </g>
</svg>"""


def generate_network_focus_svg() -> str:
    """
    Generates a high-contrast 4-Card Vector Matrix SVG in Deep Navy Slate with Mineral accents:
    Glacier Steel | Champagne Amber | Deep Sage Teal | Terracotta Copper.
    """
    return """<svg width="1000" height="148" viewBox="0 0 1000 148" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Deep Navy Card Background Gradient -->
    <linearGradient id="pil-navy-card" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E293B"/>
      <stop offset="50%" stop-color="#141E33"/>
      <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>

    <!-- Focal Card Gradient -->
    <linearGradient id="pil-focal-card" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E3A5F"/>
      <stop offset="50%" stop-color="#132B47"/>
      <stop offset="100%" stop-color="#0B1C30"/>
    </linearGradient>

    <filter id="pil-card-glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <style>
    .font-sans { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
    .font-mono { font-family: 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace; }

    @keyframes pulse-dot {
      0%, 100% { opacity: 0.4; transform: scale(0.9); }
      50% { opacity: 1; transform: scale(1.2); }
    }

    @keyframes radar-ring {
      0% { r: 3.5px; opacity: 1; }
      100% { r: 9px; opacity: 0; }
    }

    .anim-pulse {
      animation: pulse-dot 2.2s ease-in-out infinite;
    }

    .anim-radar {
      animation: radar-ring 1.8s cubic-bezier(0, 0, 0.2, 1) infinite;
    }
  </style>

  <!-- Frame Background: Deep Navy Slate -->
  <rect x="2" y="2" width="996" height="144" rx="14" fill="#090F1D" stroke="#1E293B" stroke-width="1.5"/>

  <!-- ================= CARD 1: SWITCHING ================= -->
  <g transform="translate(16, 14)">
    <rect width="230" height="120" rx="10" fill="url(#pil-navy-card)" stroke="#0284C7" stroke-width="1.2" stroke-opacity="0.8"/>
    <circle cx="18" cy="20" r="4" fill="#38BDF8" class="anim-pulse"/>
    <text x="28" y="24" fill="#7DD3FC" class="font-mono" font-size="10.5" font-weight="700" letter-spacing="0.8">SWITCHING</text>
    <text x="16" y="49" fill="#F8FAFC" class="font-sans" font-size="13" font-weight="700">Enterprise LAN</text>
    <text x="16" y="73" fill="#94A3B8" class="font-sans" font-size="11">VLAN · STP · EtherChannel</text>
    <text x="16" y="93" fill="#64748B" class="font-sans" font-size="10.5">Segmentation &amp; Redundancy</text>
  </g>

  <!-- ================= CARD 2: ROUTING ================= -->
  <g transform="translate(260, 14)">
    <rect width="230" height="120" rx="10" fill="url(#pil-navy-card)" stroke="#D97706" stroke-width="1.2" stroke-opacity="0.8"/>
    <circle cx="18" cy="20" r="4" fill="#FBBF24" class="anim-pulse"/>
    <text x="28" y="24" fill="#FDE68A" class="font-mono" font-size="10.5" font-weight="700" letter-spacing="0.8">ROUTING</text>
    <text x="16" y="49" fill="#F8FAFC" class="font-sans" font-size="13" font-weight="700">Dynamic Routing</text>
    <text x="16" y="73" fill="#94A3B8" class="font-sans" font-size="11">OSPF · EIGRP · Redistribution</text>
    <text x="16" y="93" fill="#64748B" class="font-sans" font-size="10.5">Path Selection &amp; Failover</text>
  </g>

  <!-- ================= CARD 3: AUTOMATION ================= -->
  <g transform="translate(504, 14)">
    <rect width="230" height="120" rx="10" fill="url(#pil-focal-card)" stroke="#2DD4BF" stroke-width="1.4" filter="url(#pil-card-glow)"/>
    <circle cx="18" cy="20" r="4" fill="#5EEAD4"/>
    <circle cx="18" cy="20" r="4" fill="#2DD4BF" class="anim-radar"/>
    <text x="28" y="24" fill="#99F6E4" class="font-mono" font-size="10.5" font-weight="700" letter-spacing="0.8">AUTOMATION</text>
    <text x="16" y="49" fill="#FFFFFF" class="font-sans" font-size="13" font-weight="700">Network Automation</text>
    <text x="16" y="73" fill="#CCFBF1" class="font-sans" font-size="11">Python · Ansible · Netmiko</text>
    <text x="16" y="93" fill="#99F6E4" class="font-sans" font-size="10.5">Config &amp; Compliance</text>
  </g>

  <!-- ================= CARD 4: OBSERVABILITY ================= -->
  <g transform="translate(748, 14)">
    <rect width="236" height="120" rx="10" fill="url(#pil-navy-card)" stroke="#EA580C" stroke-width="1.2" stroke-opacity="0.8"/>
    <circle cx="18" cy="20" r="4" fill="#FB923C" class="anim-pulse"/>
    <text x="28" y="24" fill="#FDBA74" class="font-mono" font-size="10.5" font-weight="700" letter-spacing="0.8">OBSERVABILITY</text>
    <text x="16" y="49" fill="#F8FAFC" class="font-sans" font-size="13" font-weight="700">Network Monitoring</text>
    <text x="16" y="73" fill="#94A3B8" class="font-sans" font-size="11">SNMP · Syslog · NetFlow</text>
    <text x="16" y="93" fill="#64748B" class="font-sans" font-size="10.5">Latency &amp; Packet Analysis</text>
  </g>
</svg>"""


def generate_network_flow_svg() -> str:
    """
    Generates a Multi-Tier AI Architecture SVG Diagram in Deep Navy Slate & Champagne Gold.
    """
    return """<svg width="1000" height="420" viewBox="0 0 1000 420" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Background Gradient -->
    <linearGradient id="pipe-navy-bg" x1="0" y1="0" x2="1000" y2="420" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#090F1D"/>
      <stop offset="50%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#080D18"/>
    </linearGradient>

    <!-- Card Background Gradient -->
    <linearGradient id="pipe-navy-card" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E293B"/>
      <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>

    <linearGradient id="pipe-focal-card" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E3A5F"/>
      <stop offset="100%" stop-color="#0F1F33"/>
    </linearGradient>

    <filter id="p-glow-teal" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3.5" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <style>
    .font-sans { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
    .font-mono { font-family: 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace; }

    @keyframes flow-fwd {
      0% { stroke-dashoffset: 24; }
      100% { stroke-dashoffset: 0; }
    }

    @keyframes pulse-dot {
      0%, 100% { opacity: 0.35; transform: scale(0.9); }
      50% { opacity: 1; transform: scale(1.2); }
    }

    @keyframes radar-ring {
      0% { r: 4px; opacity: 1; }
      100% { r: 11px; opacity: 0; }
    }

    .anim-flow-fwd {
      stroke-dasharray: 6 4;
      animation: flow-fwd 1.4s linear infinite;
    }

    .anim-pulse {
      animation: pulse-dot 2.2s ease-in-out infinite;
    }

    .anim-radar-teal {
      animation: radar-ring 1.8s cubic-bezier(0, 0, 0.2, 1) infinite;
    }
  </style>

  <!-- Container Frame -->
  <rect x="2" y="2" width="996" height="416" rx="16" fill="url(#pipe-navy-bg)" stroke="#1E293B" stroke-width="1.5"/>

  <!-- ================= SECTION LABELS ================= -->
  <text x="35" y="32" fill="#64748B" class="font-mono" font-size="10.5" font-weight="700" letter-spacing="1.5">TIER 1: REQUIREMENTS &amp; DESIGN</text>
  <text x="35" y="160" fill="#38BDF8" class="font-mono" font-size="10.5" font-weight="700" letter-spacing="1.5">TIER 2: SWITCHING, ROUTING &amp; SECURITY</text>
  <text x="35" y="300" fill="#FBBF24" class="font-mono" font-size="10.5" font-weight="700" letter-spacing="1.5">TIER 3: VALIDATION, AUTOMATION &amp; MONITORING</text>

  <!-- ================= TIER 1: DATA FOUNDATION ================= -->
  <!-- 01. Ingestion -->
  <g transform="translate(35, 45)">
    <rect width="430" height="75" rx="10" fill="url(#pipe-navy-card)" stroke="#334155" stroke-width="1.2"/>
    <circle cx="22" cy="22" r="4" fill="#38BDF8" class="anim-pulse"/>
    <text x="36" y="26" fill="#38BDF8" class="font-mono" font-size="11" font-weight="700">01. REQUIREMENTS &amp; ADDRESSING</text>
    <text x="22" y="47" fill="#F8FAFC" class="font-sans" font-size="13" font-weight="600">Capacity, Segmentation &amp; IP Plan</text>
    <text x="22" y="65" fill="#94A3B8" class="font-sans" font-size="11">VLANs · IPv4/IPv6 · Availability · Security</text>
  </g>

  <!-- Flow Line Tier 1 (1 to 2) -->
  <line x1="465" y1="82" x2="535" y2="82" stroke="#F59E0B" stroke-width="2" class="anim-flow-fwd"/>
  <polygon points="535,82 527,78 527,86" fill="#FBBF24"/>

  <!-- 02. Feature & Embedding Matrix -->
  <g transform="translate(535, 45)">
    <rect width="430" height="75" rx="10" fill="url(#pipe-navy-card)" stroke="#D97706" stroke-width="1.2"/>
    <circle cx="22" cy="22" r="4" fill="#FBBF24" class="anim-pulse"/>
    <text x="36" y="26" fill="#FBBF24" class="font-mono" font-size="11" font-weight="700">02. NETWORK DESIGN</text>
    <text x="22" y="47" fill="#F8FAFC" class="font-sans" font-size="13" font-weight="600">Topology, Redundancy &amp; Routing</text>
    <text x="22" y="65" fill="#94A3B8" class="font-sans" font-size="11">LAN/WAN · OSPF · HSRP · Firewall Policies</text>
  </g>

  <!-- Connectors from Tier 1 (02) down to Tier 2 (3 branches) -->
  <path d="M750 120 V145 H175 V175" stroke="#64748B" stroke-width="1.5" class="anim-flow-fwd"/>
  <path d="M750 120 V175" stroke="#38BDF8" stroke-width="1.8" class="anim-flow-fwd"/>
  <path d="M750 120 V145 H825 V175" stroke="#2DD4BF" stroke-width="2" class="anim-flow-fwd"/>

  <!-- ================= TIER 2: 3 CORE INTELLIGENCE BRANCHES ================= -->

  <!-- Branch A: Switching -->
  <g transform="translate(35, 175)">
    <rect width="280" height="85" rx="10" fill="url(#pipe-navy-card)" stroke="#0284C7" stroke-width="1.2"/>
    <circle cx="20" cy="22" r="4" fill="#38BDF8" class="anim-pulse"/>
    <text x="32" y="26" fill="#38BDF8" class="font-mono" font-size="10.5" font-weight="700">03A. SWITCHING</text>
    <text x="20" y="49" fill="#F8FAFC" class="font-sans" font-size="12.5" font-weight="600">VLAN &amp; Layer 2 Design</text>
    <text x="20" y="68" fill="#94A3B8" class="font-sans" font-size="10.5">STP · EtherChannel · Trunking</text>
  </g>

  <!-- Branch B: Deep Learning -->
  <g transform="translate(360, 175)">
    <rect width="280" height="85" rx="10" fill="url(#pipe-navy-card)" stroke="#D97706" stroke-width="1.2"/>
    <circle cx="20" cy="22" r="4" fill="#FBBF24" class="anim-pulse"/>
    <text x="32" y="26" fill="#FBBF24" class="font-mono" font-size="10.5" font-weight="700">03B. ROUTING</text>
    <text x="20" y="49" fill="#F8FAFC" class="font-sans" font-size="12.5" font-weight="600">Dynamic &amp; Policy Routing</text>
    <text x="20" y="68" fill="#94A3B8" class="font-sans" font-size="10.5">OSPF · EIGRP · Route Filtering</text>
  </g>

  <!-- Branch C: SECURITY & EDGE -->
  <g transform="translate(685, 175)">
    <rect width="280" height="85" rx="10" fill="url(#pipe-focal-card)" stroke="#2DD4BF" stroke-width="1.5" filter="url(#p-glow-teal)"/>
    <circle cx="20" cy="22" r="4" fill="#5EEAD4"/>
    <circle cx="20" cy="22" r="4" fill="#2DD4BF" class="anim-radar-teal"/>
    <text x="32" y="26" fill="#99F6E4" class="font-mono" font-size="10.5" font-weight="700">03C. SECURITY &amp; EDGE</text>
    <text x="20" y="49" fill="#FFFFFF" class="font-sans" font-size="12.5" font-weight="700">Firewall &amp; Secure Access</text>
    <text x="20" y="68" fill="#CCFBF1" class="font-sans" font-size="10.5">ACL · NAT · VPN · Segmentation</text>
  </g>

  <!-- Connectors from Tier 2 down to Tier 3 -->
  <path d="M175 260 V285 H330 V315" stroke="#64748B" stroke-width="1.5" class="anim-flow-fwd"/>
  <path d="M500 260 V315" stroke="#F59E0B" stroke-width="1.8" class="anim-flow-fwd"/>
  <path d="M825 260 V285 H670 V315" stroke="#2DD4BF" stroke-width="2" class="anim-flow-fwd"/>

  <!-- ================= TIER 3: SERVING, AGENTS & AUTOMATION ================= -->

  <!-- 04. Evaluation & Metrics -->
  <g transform="translate(35, 315)">
    <rect width="280" height="85" rx="10" fill="url(#pipe-navy-card)" stroke="#334155" stroke-width="1.2"/>
    <circle cx="20" cy="22" r="4" fill="#94A3B8" class="anim-pulse"/>
    <text x="32" y="26" fill="#94A3B8" class="font-mono" font-size="10.5" font-weight="700">04. VALIDATION &amp; TESTING</text>
    <text x="20" y="49" fill="#F8FAFC" class="font-sans" font-size="12.5" font-weight="600">Connectivity &amp; Failover</text>
    <text x="20" y="68" fill="#94A3B8" class="font-sans" font-size="10.5">Ping · Traceroute · Convergence</text>
  </g>

  <!-- 05. FastAPI Serving -->
  <g transform="translate(360, 315)">
    <rect width="280" height="85" rx="10" fill="url(#pipe-navy-card)" stroke="#EA580C" stroke-width="1.2"/>
    <circle cx="20" cy="22" r="4" fill="#FB923C" class="anim-pulse"/>
    <text x="32" y="26" fill="#FB923C" class="font-mono" font-size="10.5" font-weight="700">05. NETWORK AUTOMATION</text>
    <text x="20" y="49" fill="#F8FAFC" class="font-sans" font-size="12.5" font-weight="600">Config &amp; Compliance</text>
    <text x="20" y="68" fill="#94A3B8" class="font-sans" font-size="10.5">Python · Ansible · Netmiko</text>
  </g>

  <!-- 06. Monitoring & Troubleshooting -->
  <g transform="translate(685, 315)">
    <rect width="280" height="85" rx="10" fill="url(#pipe-navy-card)" stroke="#D97706" stroke-width="1.2"/>
    <circle cx="20" cy="22" r="4" fill="#FBBF24" class="anim-pulse"/>
    <text x="32" y="26" fill="#FBBF24" class="font-mono" font-size="10.5" font-weight="700">06. MONITORING &amp; OPS</text>
    <text x="20" y="49" fill="#F8FAFC" class="font-sans" font-size="12.5" font-weight="600">Health &amp; Troubleshooting</text>
    <text x="20" y="68" fill="#94A3B8" class="font-sans" font-size="10.5">SNMP · Syslog · Grafana · Wireshark</text>
  </g>
</svg>"""


def generate_network_telemetry_svg() -> str:
    """
    Generates an executive Cyber Speedway Track SVG in Deep Navy Slate & Warm Amber.
    """
    return """<svg width="1000" height="220" viewBox="0 0 1000 220" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Background Gradient -->
    <linearGradient id="track-navy-bg" x1="0" y1="0" x2="1000" y2="220" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#090F1D"/>
      <stop offset="50%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#080D18"/>
    </linearGradient>

    <!-- Area Gradient under Track: Warm Amber -->
    <linearGradient id="track-gold-area" x1="0" y1="60" x2="0" y2="200" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.25"/>
      <stop offset="60%" stop-color="#0284C7" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#090F1D" stop-opacity="0"/>
    </linearGradient>

    <!-- Track Stroke Gradient (Glacier Blue -> Teal -> Amber -> Rust) -->
    <linearGradient id="track-gold-line" x1="0" y1="0" x2="1000" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="35%" stop-color="#2DD4BF"/>
      <stop offset="70%" stop-color="#FBBF24"/>
      <stop offset="100%" stop-color="#F97316"/>
    </linearGradient>

    <!-- Glow Filter -->
    <filter id="car-gold-glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <style>
    .font-sans { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }
    .font-mono { font-family: 'JetBrains Mono', 'Fira Code', monospace; }

    @keyframes pulse-node {
      0%, 100% { r: 3.5px; opacity: 0.6; }
      50% { r: 6px; opacity: 1; filter: drop-shadow(0 0 6px #FBBF24); }
    }

    @keyframes grid-glow {
      0%, 100% { opacity: 0.15; }
      50% { opacity: 0.35; }
    }

    .anim-node { animation: pulse-node 2.2s ease-in-out infinite; }
    .anim-grid { animation: grid-glow 3s ease-in-out infinite; }
  </style>

  <!-- Frame -->
  <rect x="2" y="2" width="996" height="216" rx="14" fill="url(#track-navy-bg)" stroke="#1E293B" stroke-width="1.5"/>

  <!-- Background Telemetry Grid Lines -->
  <g class="anim-grid" stroke="#1E293B" stroke-width="0.8" stroke-dasharray="3 6" opacity="0.5">
    <line x1="50" y1="50" x2="950" y2="50"/>
    <line x1="50" y1="90" x2="950" y2="90"/>
    <line x1="50" y1="130" x2="950" y2="130"/>
    <line x1="50" y1="170" x2="950" y2="170"/>
    <line x1="200" y1="40" x2="200" y2="190"/>
    <line x1="400" y1="40" x2="400" y2="190"/>
    <line x1="600" y1="40" x2="600" y2="190"/>
    <line x1="800" y1="40" x2="800" y2="190"/>
  </g>

  <!-- HUD Header -->
  <text x="40" y="32" fill="#38BDF8" class="font-mono" font-size="11" font-weight="700" letter-spacing="1.5">TELEMETRY CIRCUIT // INFERENCE ACCELERATION TRACK</text>
  <text x="960" y="32" fill="#FBBF24" class="font-mono" font-size="10" font-weight="600" text-anchor="end">SYSTEM STATUS: HIGH VELOCITY</text>

  <!-- Filled Area Under Graph Track -->
  <path d="M 40 160 C 160 160, 240 70, 360 70 C 480 70, 540 180, 660 180 C 760 180, 830 50, 940 50 L 940 200 L 40 200 Z" fill="url(#track-gold-area)"/>

  <!-- Track Outline Base -->
  <path id="race-track" d="M 40 160 C 160 160, 240 70, 360 70 C 480 70, 540 180, 660 180 C 760 180, 830 50, 940 50" fill="none" stroke="url(#track-gold-line)" stroke-width="4.5" stroke-linecap="round" filter="url(#car-gold-glow)"/>

  <!-- Track Center Dashed Guideline -->
  <path d="M 40 160 C 160 160, 240 70, 360 70 C 480 70, 540 180, 660 180 C 760 180, 830 50, 940 50" fill="none" stroke="#FEF3C7" stroke-width="1.2" stroke-dasharray="6 8" opacity="0.8"/>

  <!-- Checkpoint Telemetry Nodes along Graph -->
  <!-- Checkpoint 1 -->
  <g transform="translate(200, 115)">
    <circle cx="0" cy="0" r="5" fill="#0F172A" stroke="#38BDF8" stroke-width="2" class="anim-node"/>
    <rect x="-40" y="12" width="80" height="18" rx="4" fill="#0F172A" stroke="#1E293B" stroke-width="1"/>
    <text x="0" y="24" fill="#94A3B8" class="font-mono" font-size="9" font-weight="600" text-anchor="middle">01. INGEST</text>
  </g>

  <!-- Checkpoint 2 -->
  <g transform="translate(360, 70)">
    <circle cx="0" cy="0" r="5" fill="#0F172A" stroke="#2DD4BF" stroke-width="2" class="anim-node"/>
    <rect x="-45" y="-26" width="90" height="18" rx="4" fill="#0F172A" stroke="#1E293B" stroke-width="1"/>
    <text x="0" y="-14" fill="#99F6E4" class="font-mono" font-size="9" font-weight="600" text-anchor="middle">02. EMBEDDINGS</text>
  </g>

  <!-- Checkpoint 3 -->
  <g transform="translate(540, 140)">
    <circle cx="0" cy="0" r="5" fill="#0F172A" stroke="#F59E0B" stroke-width="2" class="anim-node"/>
    <rect x="-40" y="12" width="80" height="18" rx="4" fill="#0F172A" stroke="#1E293B" stroke-width="1"/>
    <text x="0" y="24" fill="#FDE68A" class="font-mono" font-size="9" font-weight="600" text-anchor="middle">03. NEURAL</text>
  </g>

  <!-- Checkpoint 4 -->
  <g transform="translate(660, 180)">
    <circle cx="0" cy="0" r="5" fill="#0F172A" stroke="#FBBF24" stroke-width="2" class="anim-node"/>
    <rect x="-45" y="12" width="90" height="18" rx="4" fill="#0F172A" stroke="#1E293B" stroke-width="1"/>
    <text x="0" y="24" fill="#FEF3C7" class="font-mono" font-size="9" font-weight="600" text-anchor="middle">04. RAG / AGENT</text>
  </g>

  <!-- Checkpoint 5 (Peak Throughput) -->
  <g transform="translate(940, 50)">
    <circle cx="0" cy="0" r="6" fill="#451A03" stroke="#F97316" stroke-width="2" class="anim-node"/>
    <rect x="-55" y="-26" width="105" height="18" rx="4" fill="#1C1009" stroke="#7C2D12" stroke-width="1"/>
    <text x="-2" y="-14" fill="#FDBA74" class="font-mono" font-size="9" font-weight="700" text-anchor="middle">05. PROD SERVING</text>
  </g>

  <!-- ================= RACING TITANIUM SLATE CYBER CAR ================= -->
  <g id="cyber-speedster">
    <!-- Clean Tail Lights -->
    <rect x="-17" y="-5" width="2.5" height="3" rx="1" fill="#F97316" filter="url(#car-gold-glow)"/>
    <rect x="-17" y="2" width="2.5" height="3" rx="1" fill="#F97316" filter="url(#car-gold-glow)"/>

    <!-- Car Body in Deep Marine Slate with Amber Accents -->
    <rect x="-16" y="-6" width="32" height="12" rx="4" fill="#0F172A" stroke="#FBBF24" stroke-width="1.4"/>
    
    <!-- Windshield -->
    <polygon points="-4,-4 8,-4 5,4 -4,4" fill="#38BDF8" opacity="0.95"/>

    <!-- Headlights Beam (Amber Gold Glow) -->
    <polygon points="16,-4 42,-8 42,8 16,4" fill="#FEF08A" opacity="0.45" filter="url(#car-gold-glow)"/>
    <circle cx="16" cy="-3" r="1.8" fill="#FEF3C7"/>
    <circle cx="16" cy="3" r="1.8" fill="#FEF3C7"/>

    <!-- Rear Spoiler -->
    <line x1="-15" y1="-7" x2="-15" y2="7" stroke="#F59E0B" stroke-width="1.8" stroke-linecap="round"/>

    <!-- Titanium Wheels -->
    <circle cx="-10" cy="-6" r="2" fill="#FBBF24"/>
    <circle cx="10" cy="-6" r="2" fill="#FBBF24"/>
    <circle cx="-10" cy="6" r="2" fill="#FBBF24"/>
    <circle cx="10" cy="6" r="2" fill="#FBBF24"/>

    <!-- Motion Animation along the Track Path -->
    <animateMotion dur="4.5s" repeatCount="indefinite" rotate="auto">
      <mpath href="#race-track"/>
    </animateMotion>
  </g>
</svg>"""


def generate_readme() -> str:
    """Generates a professional GitHub Profile README focused on network engineering."""
    return """<div align="center">

# VAN · Network Engineer

[![GitHub](https://img.shields.io/badge/GitHub-vn002--tech-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/vn002-tech)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com)
[![Email](https://img.shields.io/badge/Email-Contact-D97706?style=for-the-badge&logo=gmail&logoColor=white)](mailto:wahidivansaputra@gmail.com)

**Network Engineering · Routing & Switching · Network Automation · Infrastructure Monitoring**

</div>

## Ringkasan

Profil ini berfokus pada perancangan, konfigurasi, pengujian, dan pemeliharaan jaringan. Saya tertarik membangun jaringan yang aman, terukur, mudah dipantau, dan dapat diotomatisasi.

> Tujuan: mengembangkan kompetensi network engineering dari dasar LAN/WAN sampai enterprise infrastructure, observability, dan network automation.

## Network Engineering Flow

```text
Requirements → Network Design → Lab Simulation → Configuration →
Validation → Monitoring → Troubleshooting → Documentation
```

1. **Requirements** — kebutuhan pengguna, bandwidth, availability, keamanan, dan growth.
2. **Design** — IP addressing, VLAN, routing, redundancy, dan segmentation.
3. **Lab** — validasi topologi dengan Cisco Packet Tracer, GNS3, atau EVE-NG.
4. **Configuration** — implementasi switch, router, firewall, dan layanan jaringan.
5. **Validation** — ping, traceroute, routing table, VLAN, DHCP, DNS, dan failover test.
6. **Monitoring** — traffic, latency, packet loss, CPU/memory, interface health, dan syslog.
7. **Troubleshooting** — isolasi layer 1 sampai layer 7 dengan metode systematic.
8. **Documentation** — topology, addressing plan, config backup, change log, dan runbook.

## Core Skills

| Area | Teknologi / Kompetensi |
|---|---|
| Switching | VLAN, trunking, STP, EtherChannel, LACP, spanning-tree troubleshooting |
| Routing | Static routing, OSPF, RIP, EIGRP, route redistribution, path selection |
| WAN & Edge | DHCP, DNS, NAT, ACL, VPN, firewall rules, WAN failover |
| Network Services | IPv4 subnetting, IPv6 basics, DHCP, DNS, NTP, syslog |
| Automation | Python, Netmiko, NAPALM, Ansible, config templating, API |
| Monitoring | SNMP, Prometheus, Grafana, NetFlow, syslog, packet capture |
| Tools | Cisco Packet Tracer, GNS3, Wireshark, Linux, Git, Docker |

## Lab & Project Focus

- **Enterprise LAN Lab** — VLAN, inter-VLAN routing, DHCP relay, ACL, dan trunk design.
- **OSPF Redundancy Lab** — multi-area OSPF, route summarization, failover, dan convergence test.
- **WAN/NAT Lab** — static NAT, PAT, ACL, VPN, dan internet-edge policy.
- **Network Automation** — backup konfigurasi, compliance check, dan change deployment dengan Python/Ansible.
- **Monitoring Lab** — SNMP, syslog, Grafana dashboard, alerting, latency, dan packet-loss monitoring.
- **Troubleshooting Practice** — isolation scenario untuk STP loop, routing issue, DHCP failure, ACL denial, dan DNS problem.

## Troubleshooting Method

```text
Define symptom → Verify scope → Check physical/logical layer →
Review configuration & logs → Test hypothesis → Apply fix →
Validate → Document root cause
```

## Learning Roadmap

- [ ] TCP/IP deep dive dan IPv4/IPv6 subnetting
- [ ] VLAN, STP, EtherChannel, dan enterprise switching
- [ ] Static routing, OSPF, route filtering, dan redundancy
- [ ] Firewall, VPN, NAT, ACL, dan network segmentation
- [ ] Wireshark analysis, syslog, SNMP, NetFlow, dan monitoring
- [ ] Python/Ansible untuk network automation
- [ ] Infrastructure as Code dan CI/CD untuk network changes

## GitHub

- [vn002-tech](https://github.com/vn002-tech) — profil dan repository utama
- [Network Engineering repositories](https://github.com/vn002-tech?tab=repositories) — proyek dan lab yang dipublikasikan

<div align="center">

**“Build reliable networks, verify every change, and document the journey.”**

</div>
"""


def main():
    root = Path(__file__).resolve().parent
    assets_dir = root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    # 1. Update SVG Banner
    svg_path = assets_dir / "network-engineer-profile.svg"
    svg_path.write_text(generate_network_banner(), encoding="utf-8")
    print(f"Generated network engineer SVG banner: {svg_path}")

    # 2. Update AI Pillars SVG
    pillars_svg_path = assets_dir / "network-focus.svg"
    pillars_svg_path.write_text(generate_network_focus_svg(), encoding="utf-8")
    print(f"Generated network focus SVG: {pillars_svg_path}")

    # 3. Update Network Engineering Flow SVG
    pipeline_svg_path = assets_dir / "network-engineering-flow.svg"
    pipeline_svg_path.write_text(generate_network_flow_svg(), encoding="utf-8")
    print(f"Generated network engineering flow SVG: {pipeline_svg_path}")

    # 4. Update Cyber Car Telemetry Track SVG
    track_svg_path = assets_dir / "network-telemetry.svg"
    track_svg_path.write_text(generate_network_telemetry_svg(), encoding="utf-8")
    print(f"Generated network telemetry SVG: {track_svg_path}")

    # 5. Update README.md
    readme_path = root / "README.md"
    readme_path.write_text(generate_readme(), encoding="utf-8")
    print(f"Generated README: {readme_path}")


if __name__ == "__main__":
    main()
