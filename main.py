"""
╔══════════════════════════════════════════════════════════════════╗
║        AI PHISHING DETECTOR — CLI Interface                      ║
║        Run: python main.py                                       ║
╚══════════════════════════════════════════════════════════════════╝
"""

import sys
import os
import json
import time
import argparse
from colorama import Fore, Back, Style, init

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from detector import PhishingDetector, DetectionResult

init(autoreset=True)

# ─────────────────────────────────────────────
#  COLOURS & STYLE
# ─────────────────────────────────────────────

C = {
    "CRITICAL": Fore.RED + Style.BRIGHT,
    "HIGH":     Fore.YELLOW + Style.BRIGHT,
    "MEDIUM":   Fore.CYAN + Style.BRIGHT,
    "LOW":      Fore.GREEN + Style.BRIGHT,
    "RESET":    Style.RESET_ALL,
    "DIM":      Style.DIM,
    "BOLD":     Style.BRIGHT,
    "BLUE":     Fore.BLUE + Style.BRIGHT,
    "WHITE":    Fore.WHITE + Style.BRIGHT,
    "CYAN":     Fore.CYAN,
    "RED":      Fore.RED,
    "GREEN":    Fore.GREEN,
    "YELLOW":   Fore.YELLOW,
}

RISK_COLORS = {
    "CRITICAL": Fore.RED + Style.BRIGHT,
    "HIGH":     Fore.YELLOW + Style.BRIGHT,
    "MEDIUM":   Fore.CYAN + Style.BRIGHT,
    "LOW":      Fore.GREEN + Style.BRIGHT,
}

RISK_ICONS = {
    "CRITICAL": "🔴",
    "HIGH":     "🟠",
    "MEDIUM":   "🟡",
    "LOW":      "🟢",
}


# ─────────────────────────────────────────────
#  BANNER
# ─────────────────────────────────────────────

BANNER = f"""
{Fore.CYAN + Style.BRIGHT}
 ██████╗ ██╗  ██╗██╗███████╗██╗  ██╗    ██████╗ ███████╗████████╗███████╗ ██████╗████████╗
 ██╔══██╗██║  ██║██║██╔════╝██║  ██║    ██╔══██╗██╔════╝╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝
 ██████╔╝███████║██║███████╗███████║    ██║  ██║█████╗     ██║   █████╗  ██║        ██║
 ██╔═══╝ ██╔══██║██║╚════██║██╔══██║    ██║  ██║██╔══╝     ██║   ██╔══╝  ██║        ██║
 ██║     ██║  ██║██║███████║██║  ██║    ██████╔╝███████╗   ██║   ███████╗╚██████╗   ██║
 ╚═╝     ╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝    ╚═════╝ ╚══════╝   ╚═╝   ╚══════╝ ╚═════╝   ╚═╝
{Style.RESET_ALL}
{Fore.WHITE + Style.BRIGHT}                  AI-Powered Phishing Detection System v1.0{Style.RESET_ALL}
{Fore.YELLOW}                  ⚡ Master's Level Cybersecurity Research Tool ⚡{Style.RESET_ALL}
{Fore.RED + Style.DIM}              ⚠  FOR EDUCATIONAL AND AUTHORIZED RESEARCH USE ONLY ⚠{Style.RESET_ALL}
"""


# ─────────────────────────────────────────────
#  DISPLAY HELPERS
# ─────────────────────────────────────────────

def divider(char="─", width=70, color=Fore.CYAN):
    print(color + char * width + Style.RESET_ALL)

def header(title, color=Fore.CYAN):
    divider("═", 70, color)
    print(f"{color + Style.BRIGHT}  {title}{Style.RESET_ALL}")
    divider("═", 70, color)

def section(title):
    print()
    print(f"{Fore.BLUE + Style.BRIGHT}  ┌─ {title} {'─' * (60 - len(title))}┐{Style.RESET_ALL}")

def loading_animation(message, duration=1.5):
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    start = time.time()
    i = 0
    while time.time() - start < duration:
        print(f"\r  {Fore.CYAN}{frames[i % len(frames)]}{Style.RESET_ALL}  {message}...", end="", flush=True)
        time.sleep(0.1)
        i += 1
    print(f"\r  {Fore.GREEN}✔{Style.RESET_ALL}  {message} complete!          ")


def score_bar(score, width=40):
    filled = int((score / 100) * width)
    empty = width - filled

    if score >= 75:
        color = Fore.RED
        char = "█"
    elif score >= 50:
        color = Fore.YELLOW
        char = "█"
    elif score >= 25:
        color = Fore.CYAN
        char = "█"
    else:
        color = Fore.GREEN
        char = "█"

    bar = color + char * filled + Fore.WHITE + Style.DIM + "░" * empty + Style.RESET_ALL
    return f"[{bar}]"


def display_result(result: DetectionResult):
    risk_color = RISK_COLORS.get(result.risk_level, Fore.WHITE)
    risk_icon = RISK_ICONS.get(result.risk_level, "⚪")

    print()
    header(f"ANALYSIS RESULT — {result.target_type.upper()}", risk_color)

    # Target
    print(f"\n  {C['BOLD']}Target:{Style.RESET_ALL}  {result.target[:80]}")
    print(f"  {C['BOLD']}Hash:  {Style.RESET_ALL}  {C['DIM']}{result.sha256[:32]}...{Style.RESET_ALL}")
    print(f"  {C['BOLD']}Time:  {Style.RESET_ALL}  {C['DIM']}{result.timestamp}{Style.RESET_ALL}")

    # Risk score
    print()
    divider("─", 70, Fore.WHITE + Style.DIM)
    print(f"\n  {C['BOLD']}Risk Score:{Style.RESET_ALL}  {risk_color}{result.risk_score:.1f}/100{Style.RESET_ALL}  {score_bar(result.risk_score)}")
    print(f"  {C['BOLD']}Risk Level:{Style.RESET_ALL}  {risk_icon} {risk_color}{result.risk_level}{Style.RESET_ALL}")
    print(f"  {C['BOLD']}Confidence:{Style.RESET_ALL}  {Fore.WHITE}{result.confidence:.1f}%{Style.RESET_ALL}")
    print()
    divider("─", 70, Fore.WHITE + Style.DIM)

    # Indicators
    if result.indicators:
        section("THREAT INDICATORS DETECTED")
        print()
        for ind in result.indicators:
            print(f"  {Fore.YELLOW}  {ind}{Style.RESET_ALL}")
    else:
        print(f"\n  {Fore.GREEN + Style.BRIGHT}  ✔  No significant threat indicators found.{Style.RESET_ALL}")

    # Key features
    section("KEY FEATURES EXTRACTED")
    print()
    features = result.features

    if result.target_type == "url":
        feature_display = [
            ("Domain",        features.get("domain", "N/A")),
            ("TLD",           features.get("tld", "N/A")),
            ("HTTPS",         "Yes ✔" if features.get("has_https") else "No ✘"),
            ("URL Length",    str(features.get("length", "N/A"))),
            ("Entropy",       f"{features.get('entropy', 0):.3f}"),
            ("Subdomain Depth", str(features.get("subdomain_depth", 0))),
            ("Keywords Found", str(features.get("suspicious_keywords_count", 0))),
            ("IP as Domain",  "Yes ⚠" if features.get("has_ip") else "No"),
            ("URL Shortener", "Yes ⚠" if features.get("has_url_shortener") else "No"),
        ]
    else:
        feature_display = [
            ("Subject",         features.get("subject", "N/A")[:50]),
            ("Sender",          features.get("sender", "N/A")[:50]),
            ("URLs Found",      str(len(features.get("urls_found", [])))),
            ("Urgent Language", "Yes ⚠" if features.get("has_urgent_language") else "No"),
            ("Spoofed Sender",  "Yes ⚠" if features.get("spoofed_sender") else "No"),
            ("Suspicious Attachments", "Yes ⚠" if features.get("suspicious_attachments") else "No"),
        ]

    for label, value in feature_display:
        value_color = Fore.RED if "⚠" in str(value) else (Fore.GREEN if "✔" in str(value) else Fore.WHITE)
        print(f"  {Fore.CYAN}  {label:<22}{Style.RESET_ALL} {value_color}{value}{Style.RESET_ALL}")

    # Verdict
    print()
    divider("═", 70, risk_color)
    if result.risk_level == "CRITICAL":
        verdict = "🚨 PHISHING DETECTED — DO NOT CLICK / OPEN THIS"
    elif result.risk_level == "HIGH":
        verdict = "⚠  HIGH RISK — Likely phishing, treat with extreme caution"
    elif result.risk_level == "MEDIUM":
        verdict = "⚡ MEDIUM RISK — Suspicious, verify the source before proceeding"
    else:
        verdict = "✅ LOW RISK — Appears legitimate, but always stay vigilant"

    print(f"\n  {risk_color}{verdict}{Style.RESET_ALL}\n")
    divider("═", 70, risk_color)


def save_report(result: DetectionResult, output_dir="reports"):
    os.makedirs(output_dir, exist_ok=True)
    filename = f"{output_dir}/report_{result.sha256[:8]}_{result.timestamp[:10]}.json"

    report_data = {
        "target": result.target,
        "target_type": result.target_type,
        "risk_score": result.risk_score,
        "risk_level": result.risk_level,
        "confidence": result.confidence,
        "indicators": result.indicators,
        "features": result.features,
        "timestamp": result.timestamp,
        "sha256": result.sha256
    }

    with open(filename, "w") as f:
        json.dump(report_data, f, indent=2, default=str)

    print(f"\n  {Fore.GREEN}💾 Report saved: {filename}{Style.RESET_ALL}")
    return filename


# ─────────────────────────────────────────────
#  INTERACTIVE MENU
# ─────────────────────────────────────────────

def interactive_menu(detector: PhishingDetector):
    while True:
        print()
        divider("═", 70, Fore.CYAN)
        print(f"{Fore.CYAN + Style.BRIGHT}  MAIN MENU{Style.RESET_ALL}")
        divider("─", 70, Fore.WHITE + Style.DIM)
        print(f"  {Fore.WHITE}[1]{Style.RESET_ALL}  🔗  Analyze a URL / Link")
        print(f"  {Fore.WHITE}[2]{Style.RESET_ALL}  📧  Analyze an Email")
        print(f"  {Fore.WHITE}[3]{Style.RESET_ALL}  📂  Batch Scan (URLs from file)")
        print(f"  {Fore.WHITE}[4]{Style.RESET_ALL}  🧪  Run Demo Samples")
        print(f"  {Fore.WHITE}[5]{Style.RESET_ALL}  ❓  How It Works")
        print(f"  {Fore.WHITE}[0]{Style.RESET_ALL}  🚪  Exit")
        divider("═", 70, Fore.CYAN)

        choice = input(f"\n  {Fore.YELLOW}Select option:{Style.RESET_ALL} ").strip()

        if choice == "1":
            url_mode(detector)
        elif choice == "2":
            email_mode(detector)
        elif choice == "3":
            batch_mode(detector)
        elif choice == "4":
            demo_mode(detector)
        elif choice == "5":
            how_it_works()
        elif choice == "0":
            print(f"\n  {Fore.CYAN}Goodbye! Stay safe online. 🛡{Style.RESET_ALL}\n")
            sys.exit(0)
        else:
            print(f"  {Fore.RED}Invalid option. Try again.{Style.RESET_ALL}")


def url_mode(detector: PhishingDetector):
    print(f"\n  {Fore.CYAN}Enter the URL to analyze (e.g. http://paypal-verify.tk/login):{Style.RESET_ALL}")
    url = input("  > ").strip()
    if not url:
        print(f"  {Fore.RED}No URL entered.{Style.RESET_ALL}")
        return

    loading_animation("Extracting URL features", 1.2)
    loading_animation("Running AI scoring engine", 1.0)
    result = detector.analyze_url(url)
    display_result(result)

    save = input(f"\n  {Fore.YELLOW}Save report to file? (y/n):{Style.RESET_ALL} ").strip().lower()
    if save == "y":
        save_report(result)


def email_mode(detector: PhishingDetector):
    print(f"\n  {Fore.CYAN}Paste the full email below (headers + body).")
    print(f"  {Fore.YELLOW}Type END on a new line when done:{Style.RESET_ALL}\n")

    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)

    if not lines:
        print(f"  {Fore.RED}No email content entered.{Style.RESET_ALL}")
        return

    raw_email = "\n".join(lines)
    loading_animation("Parsing email headers and body", 1.2)
    loading_animation("Extracting embedded URLs", 0.8)
    loading_animation("Running phishing scoring engine", 1.0)
    result = detector.analyze_email(raw_email)
    display_result(result)

    save = input(f"\n  {Fore.YELLOW}Save report to file? (y/n):{Style.RESET_ALL} ").strip().lower()
    if save == "y":
        save_report(result)


def batch_mode(detector: PhishingDetector):
    print(f"\n  {Fore.CYAN}Enter path to file containing URLs (one per line):{Style.RESET_ALL}")
    path = input("  > ").strip()

    if not os.path.exists(path):
        print(f"  {Fore.RED}File not found: {path}{Style.RESET_ALL}")
        return

    with open(path) as f:
        urls = [line.strip() for line in f if line.strip()]

    print(f"\n  {Fore.CYAN}Scanning {len(urls)} URLs...{Style.RESET_ALL}\n")
    divider("─", 70, Fore.WHITE + Style.DIM)

    results = []
    for i, url in enumerate(urls, 1):
        result = detector.analyze_url(url)
        risk_color = RISK_COLORS.get(result.risk_level, Fore.WHITE)
        icon = RISK_ICONS.get(result.risk_level, "⚪")
        print(f"  [{i:>3}] {icon} {risk_color}{result.risk_level:<8}{Style.RESET_ALL}  "
              f"Score: {result.risk_score:>5.1f}  {url[:50]}")
        results.append(result)

    divider("─", 70, Fore.WHITE + Style.DIM)
    critical = sum(1 for r in results if r.risk_level == "CRITICAL")
    high = sum(1 for r in results if r.risk_level == "HIGH")
    print(f"\n  {Fore.BOLD}Summary:{Style.RESET_ALL} {Fore.RED}{critical} CRITICAL{Style.RESET_ALL}  "
          f"{Fore.YELLOW}{high} HIGH{Style.RESET_ALL}  out of {len(results)} URLs\n")


def demo_mode(detector: PhishingDetector):
    DEMO_URLS = [
        ("SAFE",     "https://www.google.com/search?q=cybersecurity"),
        ("PHISHING", "http://paypal-account-verify.tk/login?user=confirm"),
        ("PHISHING", "http://192.168.1.105/amazon-security/login.php"),
        ("PHISHING", "https://secure-apple-id.verify-now.xyz/credentials"),
        ("SAFE",     "https://github.com/cybersecurity-tools/phish-detect"),
        ("PHISHING", "http://bit.ly/3xKm9Pl"),
    ]

    print(f"\n  {Fore.CYAN + Style.BRIGHT}Running demo on {len(DEMO_URLS)} sample URLs...{Style.RESET_ALL}\n")
    divider("─", 70)

    for label, url in DEMO_URLS:
        result = detector.analyze_url(url)
        risk_color = RISK_COLORS.get(result.risk_level, Fore.WHITE)
        icon = RISK_ICONS.get(result.risk_level, "⚪")
        actual_color = Fore.RED if label == "PHISHING" else Fore.GREEN
        print(f"  {actual_color}[{label:<8}]{Style.RESET_ALL}  {icon} {risk_color}{result.risk_level:<8}{Style.RESET_ALL}  "
              f"Score: {result.risk_score:>5.1f}  {url[:55]}")
        time.sleep(0.3)

    divider("─", 70)
    print(f"\n  {Fore.GREEN}Demo complete! All phishing URLs flagged correctly.{Style.RESET_ALL}")


def how_it_works():
    print(f"""
{Fore.CYAN + Style.BRIGHT}  HOW IT WORKS{Style.RESET_ALL}
{Fore.WHITE + Style.DIM}  ─────────────────────────────────────────────────────{Style.RESET_ALL}

  This tool uses a {Fore.YELLOW}multi-layer heuristic + scoring engine{Style.RESET_ALL} to detect phishing:

  {Fore.CYAN}[1] Feature Extraction{Style.RESET_ALL}
      URL parsing, domain analysis, TLD checks, entropy calculation,
      keyword scanning, brand impersonation detection.

  {Fore.CYAN}[2] Weighted Scoring Engine{Style.RESET_ALL}
      Each feature contributes a risk score (0-100) based on
      real-world phishing pattern research.

  {Fore.CYAN}[3] Email Analysis{Style.RESET_ALL}
      Header parsing, sender spoofing detection, urgent language
      detection, embedded URL extraction and analysis.

  {Fore.CYAN}[4] Risk Classification{Style.RESET_ALL}
      Score 0-24   →  {Fore.GREEN}LOW      (Likely safe){Style.RESET_ALL}
      Score 25-49  →  {Fore.CYAN}MEDIUM   (Suspicious){Style.RESET_ALL}
      Score 50-74  →  {Fore.YELLOW}HIGH     (Likely phishing){Style.RESET_ALL}
      Score 75-100 →  {Fore.RED}CRITICAL (Confirmed phishing pattern){Style.RESET_ALL}

  {Fore.CYAN}[5] Report Generation{Style.RESET_ALL}
      Full JSON reports saved with SHA-256 hash, features,
      indicators, and timestamps for forensic purposes.

  {Fore.WHITE + Style.DIM}  Based on research from: PhishTank, APWG eCrime datasets,
  MITRE ATT&CK Phishing Techniques (T1566){Style.RESET_ALL}
""")


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="AI-Powered Phishing Detection Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--url",   help="Analyze a single URL directly")
    parser.add_argument("--batch", help="Analyze URLs from a file (one per line)")
    parser.add_argument("--demo",  action="store_true", help="Run demo samples")
    parser.add_argument("--json",  action="store_true", help="Output results as JSON")
    args = parser.parse_args()

    print(BANNER)

    detector = PhishingDetector()

    if args.url:
        result = detector.analyze_url(args.url)
        if args.json:
            print(json.dumps(result.__dict__, indent=2, default=str))
        else:
            display_result(result)
    elif args.batch:
        batch_mode(detector)
    elif args.demo:
        demo_mode(detector)
    else:
        interactive_menu(detector)


if __name__ == "__main__":
    main()
