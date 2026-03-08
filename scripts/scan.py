#!/usr/bin/env python3
"""
mobile-hig-audit/scripts/scan.py
─────────────────────────────────
Static code scanner for mobile app HIG / store-policy compliance.
Supports: React Native, Swift/SwiftUI, Kotlin/Jetpack Compose, and generic JS/TS.

Usage:
    python scan.py --path ./my-app
    python scan.py --path ./my-app --platform ios
    python scan.py --path ./my-app --platform android
    python scan.py --path ./my-app --platform both --output report.json

Output: structured findings grouped by severity and category.
"""

import os
import re
import sys
import json
import argparse
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import Optional


# ─────────────────────────────────────────────────────────────
# Data structures
# ─────────────────────────────────────────────────────────────

@dataclass
class Finding:
    severity: str          # CRITICAL | IMPORTANT | IMPROVEMENT
    category: str
    title: str
    guideline: str
    problem: str
    fix: str
    file: str
    line: Optional[int] = None

    def __str__(self):
        loc = f"{self.file}:{self.line}" if self.line else self.file
        sev_icons = {"CRITICAL": "🔴", "IMPORTANT": "🟡", "IMPROVEMENT": "🟢"}
        icon = sev_icons.get(self.severity, "⚪")
        return (
            f"\n{icon} [{self.severity}] {self.category} — {self.title}\n"
            f"  Location:  {loc}\n"
            f"  Guideline: {self.guideline}\n"
            f"  Problem:   {self.problem}\n"
            f"  Fix:       {self.fix}\n"
        )


# ─────────────────────────────────────────────────────────────
# File discovery
# ─────────────────────────────────────────────────────────────

EXTENSIONS = {
    "ios":     {".swift", ".m", ".h", ".storyboard", ".xib", ".plist"},
    "android": {".kt", ".java", ".xml"},
    "rn":      {".js", ".jsx", ".ts", ".tsx"},
}

IGNORE_DIRS = {
    "node_modules", ".git", "build", "dist", ".gradle", "Pods",
    "DerivedData", "__pycache__", ".expo", "android/build", "ios/build",
}

def collect_files(root: Path, platform: str) -> list[Path]:
    allowed_exts: set[str] = set()
    if platform in ("ios", "both"):
        allowed_exts |= EXTENSIONS["ios"]
    if platform in ("android", "both"):
        allowed_exts |= EXTENSIONS["android"]
    allowed_exts |= EXTENSIONS["rn"]  # always include RN

    files = []
    for p in root.rglob("*"):
        if any(ignored in p.parts for ignored in IGNORE_DIRS):
            continue
        if p.suffix in allowed_exts and p.is_file():
            files.append(p)
    return files


# ─────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────

def read_file(path: Path) -> list[str]:
    try:
        return path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except Exception:
        return []

def grep(lines: list[str], pattern: str, flags=0) -> list[tuple[int, str]]:
    rx = re.compile(pattern, flags)
    return [(i + 1, line) for i, line in enumerate(lines) if rx.search(line)]


# ─────────────────────────────────────────────────────────────
# Check functions — each returns a list[Finding]
# ─────────────────────────────────────────────────────────────

def check_hardcoded_colors(files: list[Path]) -> list[Finding]:
    """Detects hardcoded RGB/hex colors instead of semantic color tokens."""
    findings = []
    patterns = [
        # React Native StyleSheet colors
        r"(?:color|backgroundColor|borderColor|tintColor)\s*:\s*['\"]#[0-9a-fA-F]{3,8}['\"]",
        r"(?:color|backgroundColor|borderColor|tintColor)\s*:\s*['\"]rgb",
        # Swift UIColor with hardcoded values
        r"UIColor\(red:",
        r"UIColor\(displayP3Red:",
        # Kotlin Color hardcoded
        r"Color\(0x[0-9a-fA-F]{6,8}\)",
        r"Color\.parseColor\(",
        r"#[0-9a-fA-F]{6,8}\"",   # XML color hardcoded
    ]
    for path in files:
        lines = read_file(path)
        for pat in patterns:
            for lineno, line in grep(lines, pat, re.IGNORECASE):
                if "test" in str(path).lower() or "mock" in str(path).lower():
                    continue
                findings.append(Finding(
                    severity="IMPORTANT",
                    category="Dark Mode / Theming",
                    title="Hardcoded color value",
                    guideline="Apple HIG – Dark Mode | Material Design 3 – Color System",
                    problem=f"Hardcoded color found: `{line.strip()}`",
                    fix="Use semantic color tokens: UIColor.label / systemBackground (iOS), "
                        "?attr/colorSurface (Android), or a design token from your theme.",
                    file=str(path),
                    line=lineno,
                ))
    return findings


def check_missing_accessibility_labels(files: list[Path]) -> list[Finding]:
    """
    Detects interactive elements (images, buttons, touchables) that likely
    lack accessibility labels.
    """
    findings = []
    rn_patterns = [
        # Image without accessibilityLabel or accessible={false}
        (r"<Image\b(?![^>]*accessibilityLabel)(?![^>]*accessible\s*=\s*\{false\})", "React Native Image"),
        # TouchableOpacity/Pressable without accessibilityLabel
        (r"<TouchableOpacity\b(?![^>]*accessibilityLabel)", "React Native TouchableOpacity"),
        (r"<Pressable\b(?![^>]*accessibilityLabel)", "React Native Pressable"),
    ]
    swift_patterns = [
        # Swift UIImageView or UIButton without accessibilityLabel
        (r"\.accessibilityLabel\s*=\s*nil", "Swift: accessibilityLabel explicitly set to nil"),
    ]
    for path in files:
        lines = read_file(path)
        source_patterns = rn_patterns if path.suffix in {".js", ".jsx", ".ts", ".tsx"} else []
        if path.suffix == ".swift":
            source_patterns = swift_patterns
        for pat, desc in source_patterns:
            for lineno, line in grep(lines, pat):
                findings.append(Finding(
                    severity="IMPORTANT",
                    category="Accessibility",
                    title=f"Potentially missing accessibility label — {desc}",
                    guideline="Apple HIG – Accessibility / VoiceOver | Android – TalkBack",
                    problem=f"Element may lack an accessibility label: `{line.strip()}`",
                    fix="Add accessibilityLabel (RN), accessibilityLabel (Swift), "
                        "or contentDescription (Android/Kotlin) to all interactive elements.",
                    file=str(path),
                    line=lineno,
                ))
    return findings


def check_font_size_units(files: list[Path]) -> list[Finding]:
    """Detects font sizes in dp/px on Android (should be sp)."""
    findings = []
    for path in files:
        if path.suffix not in {".xml", ".kt", ".java"}:
            continue
        lines = read_file(path)
        # XML: textSize in dp or px
        for lineno, line in grep(lines, r"android:textSize\s*=\s*['\"][\d.]+(?:dp|px)['\"]"):
            findings.append(Finding(
                severity="IMPORTANT",
                category="Typography",
                title="Font size using dp or px instead of sp",
                guideline="Material Design 3 – Type Scale | Android Accessibility",
                problem=f"Font size must use `sp` to respect user font scaling: `{line.strip()}`",
                fix="Change the unit to `sp` (e.g., `16sp` instead of `16dp`).",
                file=str(path),
                line=lineno,
            ))
    return findings


def check_touch_targets(files: list[Path]) -> list[Finding]:
    """Flags suspiciously small explicit size/height/width values for interactive elements."""
    findings = []
    small_val_pattern = re.compile(
        r"(?:width|height|minWidth|minHeight|size)\s*:\s*(\d+)",
        re.IGNORECASE
    )
    for path in files:
        if path.suffix not in {".js", ".jsx", ".ts", ".tsx"}:
            continue
        lines = read_file(path)
        for lineno, line in enumerate(lines, 1):
            for m in small_val_pattern.finditer(line):
                val = int(m.group(1))
                if 1 < val < 40:
                    findings.append(Finding(
                        severity="IMPORTANT",
                        category="Touch Targets",
                        title=f"Potentially undersized touch target ({val}px/pt)",
                        guideline="Apple HIG – Touch Targets (44pt min) | Material Design 3 – Touch Targets (48dp min)",
                        problem=f"Explicit size {val} is below minimum touch target. Line: `{line.strip()}`",
                        fix="Minimum 44pt (iOS) / 48dp (Android). Use `minWidth`/`minHeight` "
                            "to keep visual size small while expanding the touch area.",
                        file=str(path),
                        line=lineno,
                    ))
    return findings


def check_missing_privacy_manifest(root: Path, platform: str) -> list[Finding]:
    """Checks for presence of PrivacyInfo.xcprivacy (iOS)."""
    if platform not in ("ios", "both"):
        return []
    manifest = list(root.rglob("PrivacyInfo.xcprivacy"))
    if not manifest:
        return [Finding(
            severity="CRITICAL",
            category="Privacy — iOS",
            title="Missing PrivacyInfo.xcprivacy (Privacy Manifest)",
            guideline="Apple App Store Review Guidelines – Privacy Manifest (required since 2024)",
            problem="No PrivacyInfo.xcprivacy found in project. Required for all apps using "
                    "APIs that access user data, including many third-party SDKs.",
            fix="Add PrivacyInfo.xcprivacy to the app target and declare all required reason APIs. "
               "See: developer.apple.com/documentation/bundleresources/privacy_manifest_files",
            file=str(root),
        )]
    return []


def check_ios_usage_descriptions(root: Path, platform: str) -> list[Finding]:
    """Checks Info.plist for missing NSUsageDescription strings."""
    if platform not in ("ios", "both"):
        return []
    findings = []
    plist_files = list(root.rglob("Info.plist"))
    if not plist_files:
        return []

    usage_keys = [
        "NSCameraUsageDescription",
        "NSLocationWhenInUseUsageDescription",
        "NSLocationAlwaysAndWhenInUseUsageDescription",
        "NSPhotoLibraryUsageDescription",
        "NSPhotoLibraryAddUsageDescription",
        "NSMicrophoneUsageDescription",
        "NSContactsUsageDescription",
        "NSCalendarsUsageDescription",
        "NSHealthShareUsageDescription",
        "NSHealthUpdateUsageDescription",
        "NSBluetoothAlwaysUsageDescription",
        "NSFaceIDUsageDescription",
        "NSUserTrackingUsageDescription",
    ]

    for plist_path in plist_files:
        content = plist_path.read_text(encoding="utf-8", errors="ignore")
        for key in usage_keys:
            if key in content:
                # Check that the value after the key is not empty
                pattern = rf"<key>{re.escape(key)}</key>\s*<string>(.*?)</string>"
                m = re.search(pattern, content, re.DOTALL)
                if m and len(m.group(1).strip()) < 10:
                    findings.append(Finding(
                        severity="CRITICAL",
                        category="Privacy — iOS",
                        title=f"Vague usage description: {key}",
                        guideline="Apple App Store Review Guidelines – 5.1.1 Privacy",
                        problem=f"'{key}' has a very short or empty description: '{m.group(1).strip()}'. "
                                "Generic strings cause rejection.",
                        fix="Write a clear, user-facing explanation of WHY the app needs this permission. "
                            "Example: 'We use your camera to scan product barcodes for price comparison.'",
                        file=str(plist_path),
                    ))
    return findings


def check_deprecated_back_press(files: list[Path], platform: str) -> list[Finding]:
    """Detects use of deprecated onBackPressed() in Android."""
    if platform not in ("android", "both"):
        return []
    findings = []
    for path in files:
        if path.suffix not in {".kt", ".java"}:
            continue
        lines = read_file(path)
        for lineno, line in grep(lines, r"override fun onBackPressed\(\)|\.onBackPressed\(\)"):
            findings.append(Finding(
                severity="CRITICAL",
                category="Navigation — Android",
                title="Deprecated onBackPressed() usage",
                guideline="Android – Predictive Back Gesture (mandatory Android 15+)",
                problem=f"onBackPressed() is deprecated and blocks the Predictive Back gesture: `{line.strip()}`",
                fix="Replace with OnBackPressedCallback via OnBackPressedDispatcher:\n"
                    "  onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {\n"
                    "    override fun handleOnBackPressed() { /* your logic */ }\n"
                    "  })",
                file=str(path),
                line=lineno,
            ))
    return findings


def check_missing_edge_to_edge(files: list[Path], platform: str) -> list[Finding]:
    """Checks whether edge-to-edge is implemented in Android activities."""
    if platform not in ("android", "both"):
        return []
    findings = []
    activity_files = [p for p in files if p.suffix in {".kt", ".java"} and "Activity" in p.name]
    for path in activity_files:
        content = path.read_text(encoding="utf-8", errors="ignore")
        if "setDecorFitsSystemWindows" not in content and "enableEdgeToEdge" not in content:
            findings.append(Finding(
                severity="IMPORTANT",
                category="Layout — Android",
                title="Edge-to-edge not implemented in Activity",
                guideline="Android 15+ – Edge-to-Edge enforcement",
                problem=f"Activity does not call setDecorFitsSystemWindows or enableEdgeToEdge: {path.name}",
                fix="Call WindowCompat.setDecorFitsSystemWindows(window, false) in onCreate(), "
                    "then handle WindowInsets with ViewCompat.setOnApplyWindowInsetsListener().",
                file=str(path),
            ))
    return findings


def check_hardcoded_strings_android(files: list[Path], platform: str) -> list[Finding]:
    """Detects hardcoded text in Android XML layouts (should be in strings.xml)."""
    if platform not in ("android", "both"):
        return []
    findings = []
    for path in files:
        if path.suffix != ".xml" or "layout" not in str(path):
            continue
        lines = read_file(path)
        for lineno, line in grep(lines, r'android:text\s*=\s*"[^@][^"]{3,}"'):
            if any(skip in line for skip in ["TODO", "FIXME", "<!--"]):
                continue
            findings.append(Finding(
                severity="IMPROVEMENT",
                category="Localization — Android",
                title="Hardcoded string in layout",
                guideline="Android Developer Best Practices – String Resources",
                problem=f"Hardcoded text string found: `{line.strip()}`",
                fix="Move the string to res/values/strings.xml and reference with @string/key_name.",
                file=str(path),
                line=lineno,
            ))
    return findings


def check_missing_content_description_android(files: list[Path], platform: str) -> list[Finding]:
    """Checks for ImageView/ImageButton without contentDescription in Android XML."""
    if platform not in ("android", "both"):
        return []
    findings = []
    for path in files:
        if path.suffix != ".xml" or "layout" not in str(path):
            continue
        lines = read_file(path)
        content = "\n".join(lines)
        # Find ImageView blocks
        for m in re.finditer(r"<(?:ImageView|ImageButton)([^>]*?)(?:/>|>)", content, re.DOTALL):
            block = m.group(0)
            if "contentDescription" not in block and 'tools:ignore="ContentDescription"' not in block:
                lineno = content[:m.start()].count("\n") + 1
                findings.append(Finding(
                    severity="IMPORTANT",
                    category="Accessibility — Android",
                    title="ImageView/ImageButton missing contentDescription",
                    guideline="Material Design 3 – Accessibility | Google Play Accessibility Policy",
                    problem="Image element without contentDescription — invisible to TalkBack users.",
                    fix="Add android:contentDescription=\"@string/description\" for informational images. "
                        "For decorative images, use android:contentDescription=\"\" or "
                        "android:importantForAccessibility=\"no\".",
                    file=str(path),
                    line=lineno,
                ))
    return findings


def check_target_sdk_android(root: Path, platform: str) -> list[Finding]:
    """Checks targetSdkVersion in build.gradle files."""
    if platform not in ("android", "both"):
        return []
    findings = []
    MIN_TARGET_SDK = 35

    gradle_files = list(root.rglob("build.gradle")) + list(root.rglob("build.gradle.kts"))
    for path in gradle_files:
        lines = read_file(path)
        for lineno, line in grep(lines, r"targetSdk(?:Version)?\s*[=:]\s*(\d+)"):
            m = re.search(r"targetSdk(?:Version)?\s*[=:]\s*(\d+)", line)
            if m:
                val = int(m.group(1))
                if val < MIN_TARGET_SDK:
                    findings.append(Finding(
                        severity="CRITICAL",
                        category="Technical — Android",
                        title=f"targetSdkVersion {val} is below required minimum ({MIN_TARGET_SDK})",
                        guideline="Google Play – Target API Level Requirements (Aug 2025)",
                        problem=f"App targets API {val}. Google Play requires API {MIN_TARGET_SDK} "
                                "(Android 15) for all new apps and updates since August 31, 2025.",
                        fix=f"Update targetSdk to {MIN_TARGET_SDK} in build.gradle and resolve "
                            "any Android 15 behavior change incompatibilities.",
                        file=str(path),
                        line=lineno,
                    ))
    return findings


def check_deprecated_navigation_view(files: list[Path], platform: str) -> list[Finding]:
    """Detects deprecated NavigationView (should be NavigationStack in SwiftUI)."""
    if platform not in ("ios", "both"):
        return []
    findings = []
    for path in files:
        if path.suffix not in {".swift", ".js", ".jsx", ".ts", ".tsx"}:
            continue
        lines = read_file(path)
        for lineno, line in grep(lines, r"\bNavigationView\b"):
            findings.append(Finding(
                severity="IMPORTANT",
                category="Navigation — iOS",
                title="Deprecated NavigationView",
                guideline="Apple HIG – Navigation | SwiftUI (deprecated since iOS 16)",
                problem=f"NavigationView is deprecated and causes layout bugs on iOS 16+: `{line.strip()}`",
                fix="Replace with NavigationStack (single-column) or NavigationSplitView (iPad multi-column).",
                file=str(path),
                line=lineno,
            ))
    return findings


def check_ignore_safe_area_on_content(files: list[Path], platform: str) -> list[Finding]:
    """Detects .ignoresSafeArea() applied to non-background elements."""
    if platform not in ("ios", "both"):
        return []
    findings = []
    for path in files:
        if path.suffix not in {".swift"}:
            continue
        lines = read_file(path)
        for lineno, line in grep(lines, r"\.ignoresSafeArea\("):
            # Flag if it's on Text, Button, VStack, List, ScrollView (not on background/ZStack)
            if any(kw in line for kw in ["Text(", "Button(", "List(", "ScrollView(", "Form("]):
                findings.append(Finding(
                    severity="IMPORTANT",
                    category="Layout — iOS",
                    title=".ignoresSafeArea() on potentially interactive content",
                    guideline="Apple HIG – Safe Areas (Layout Region Dimensions)",
                    problem=f".ignoresSafeArea() on interactive content may place elements under Dynamic Island "
                            f"or home indicator: `{line.strip()}`",
                    fix="Use .ignoresSafeArea() only on background/decorative elements. "
                        "Interactive content must always respect safe area insets.",
                    file=str(path),
                    line=lineno,
                ))
    return findings


def check_iap_restore_button(files: list[Path], platform: str) -> list[Finding]:
    """Heuristically checks for missing Restore Purchases button in RN/iOS apps with IAP."""
    if platform not in ("ios", "both"):
        return []
    has_iap = False
    has_restore = False
    for path in files:
        content = " ".join(read_file(path)).lower()
        if any(k in content for k in ["storekit", "inapppurchase", "purchase", "in-app-purchase", "react-native-iap"]):
            has_iap = True
        if any(k in content for k in ["restorepurchase", "restore_purchase", "restorePurchase"]):
            has_restore = True

    if has_iap and not has_restore:
        return [Finding(
            severity="CRITICAL",
            category="Monetization — iOS",
            title="IAP detected but no Restore Purchases button found",
            guideline="Apple App Store Review Guidelines – 3.1.1 In-App Purchase",
            problem="App uses in-app purchases but no 'Restore Purchases' call was detected. "
                    "This is required for non-consumable IAP and subscriptions.",
            fix="Implement a visible 'Restore Purchases' button that calls "
                "SKPaymentQueue.default().restoreCompletedTransactions() (StoreKit 1) "
                "or Transaction.currentEntitlements (StoreKit 2).",
            file="(project-wide scan)",
        )]
    return []


def check_privacy_policy_link(files: list[Path]) -> list[Finding]:
    """Checks whether a privacy policy link/URL is referenced in the codebase."""
    for path in files:
        content = " ".join(read_file(path)).lower()
        if any(k in content for k in ["privacypolicy", "privacy_policy", "privacy-policy", "privacy policy"]):
            return []
    return [Finding(
        severity="IMPORTANT",
        category="Privacy",
        title="No privacy policy reference found in codebase",
        guideline="Apple App Store Guidelines – 5.1.1 | Google Play – Privacy Policy requirement",
        problem="No reference to a privacy policy URL found. Both stores require a privacy policy "
                "accessible inside the app.",
        fix="Add a link to your privacy policy in the app (e.g., in Settings or onboarding). "
            "Also ensure the URL is set in App Store Connect and Google Play Console.",
        file="(project-wide scan)",
    )]


def check_account_deletion(files: list[Path]) -> list[Finding]:
    """Checks if account deletion is mentioned in the codebase."""
    for path in files:
        content = " ".join(read_file(path)).lower()
        if any(k in content for k in ["deleteaccount", "delete_account", "delete account", "deleteUser"]):
            return []
    # Only flag if login is present
    for path in files:
        content = " ".join(read_file(path)).lower()
        if any(k in content for k in ["login", "signin", "sign_in", "auth"]):
            return [Finding(
                severity="CRITICAL",
                category="Privacy",
                title="Account deletion flow not detected",
                guideline="Apple App Store Guidelines – 5.1.1 (required since 2022)",
                problem="App appears to have authentication but no account deletion flow was found. "
                        "Apple requires in-app account deletion for all apps that allow account creation.",
                fix="Implement an in-app 'Delete Account' option that removes the account and "
                    "all associated personal data. Must be findable in the app (e.g., in Settings).",
                file="(project-wide scan)",
            )]
    return []


# ─────────────────────────────────────────────────────────────
# Runner
# ─────────────────────────────────────────────────────────────

def run_scan(root: Path, platform: str) -> list[Finding]:
    print(f"📂 Scanning: {root}")
    print(f"🎯 Platform: {platform}\n")

    files = collect_files(root, platform)
    print(f"📄 Files found: {len(files)}\n")

    all_checks = [
        ("Hardcoded colors",             lambda: check_hardcoded_colors(files)),
        ("Accessibility labels",          lambda: check_missing_accessibility_labels(files)),
        ("Font size units (Android)",     lambda: check_font_size_units(files)),
        ("Touch target sizes",            lambda: check_touch_targets(files)),
        ("Privacy manifest (iOS)",        lambda: check_missing_privacy_manifest(root, platform)),
        ("iOS usage descriptions",        lambda: check_ios_usage_descriptions(root, platform)),
        ("Deprecated back press (Android)",lambda: check_deprecated_back_press(files, platform)),
        ("Edge-to-edge (Android)",        lambda: check_missing_edge_to_edge(files, platform)),
        ("Hardcoded strings (Android)",   lambda: check_hardcoded_strings_android(files, platform)),
        ("Missing contentDescription",    lambda: check_missing_content_description_android(files, platform)),
        ("Target SDK (Android)",          lambda: check_target_sdk_android(root, platform)),
        ("Deprecated NavigationView (iOS)",  lambda: check_deprecated_navigation_view(files, platform)),
        ("ignoresSafeArea on content (iOS)",  lambda: check_ignore_safe_area_on_content(files, platform)),
        ("IAP restore button (iOS)",          lambda: check_iap_restore_button(files, platform)),
        ("Privacy policy link",           lambda: check_privacy_policy_link(files)),
        ("Account deletion",              lambda: check_account_deletion(files)),
    ]

    findings: list[Finding] = []
    for name, check_fn in all_checks:
        try:
            result = check_fn()
            if result:
                print(f"  ⚠️  {name}: {len(result)} finding(s)")
            findings.extend(result)
        except Exception as e:
            print(f"  ❌ {name}: scan error — {e}")

    return findings


def print_summary(findings: list[Finding]) -> None:
    critical = [f for f in findings if f.severity == "CRITICAL"]
    important = [f for f in findings if f.severity == "IMPORTANT"]
    improvement = [f for f in findings if f.severity == "IMPROVEMENT"]

    print("\n" + "═" * 60)
    print("SCAN SUMMARY")
    print("═" * 60)
    print(f"  🔴 CRITICAL:    {len(critical)}")
    print(f"  🟡 IMPORTANT:   {len(important)}")
    print(f"  🟢 IMPROVEMENT: {len(improvement)}")
    print(f"  📊 TOTAL:       {len(findings)}")
    print("═" * 60)

    if critical:
        print("\n🔴 CRITICAL FINDINGS (fix before submitting):\n")
        for f in critical:
            print(f)
    if important:
        print("\n🟡 IMPORTANT FINDINGS:\n")
        for f in important:
            print(f)
    if improvement:
        print("\n🟢 IMPROVEMENT SUGGESTIONS:\n")
        for f in improvement:
            print(f)


def main():
    parser = argparse.ArgumentParser(
        description="Static code scanner for mobile HIG / store policy compliance."
    )
    parser.add_argument("--path", required=True, help="Root path of the mobile project")
    parser.add_argument(
        "--platform",
        choices=["ios", "android", "both"],
        default="both",
        help="Target platform (default: both)",
    )
    parser.add_argument("--output", help="Optional: save findings as JSON to this file path")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    if not root.exists():
        print(f"❌ Path not found: {root}")
        sys.exit(1)

    findings = run_scan(root, args.platform)
    print_summary(findings)

    if args.output:
        out_path = Path(args.output)
        out_path.write_text(
            json.dumps([asdict(f) for f in findings], indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        print(f"\n💾 Findings saved to: {out_path}")


if __name__ == "__main__":
    main()
