# Mobile App Audit Report

**App:** [App Name]
**Platform(s):** [ ] iOS  [ ] Android  [ ] Both
**App Category:** [e.g., B2C / B2B / GovTech / Children / Health / Finance / AI Generative]
**Audited by:** [Name / AI Agent]
**Date:** [YYYY-MM-DD]
**Code version / Build:** [Git hash or build number]
**Submission target:** [ ] App Store  [ ] Google Play  [ ] Both

---

## Executive Summary

> 2–3 sentences summarizing the overall status: is the app ready for submission, what are the blocking issues, and what is the risk level.

**Overall status:** 🔴 Not Ready / 🟡 Conditionally Ready / 🟢 Ready for Submission

### Per-Category Score (0–10, target 10/10)
| Category | Score | Notes |
|---|---|---|
| Navigation & Structure | /10 | |
| Touch Targets & Gestures | /10 | |
| Typography | /10 | |
| Dark Mode / Theming | /10 | |
| Accessibility | /10 | |
| Privacy & Permissions | /10 | |
| Store Policies | /10 | |
| Technical Quality | /10 | |
| **Overall** | **/10** | |

| Severity | Count |
|---|---|
| 🔴 Critical (blocks submission) | 0 |
| 🟡 Important (high risk / UX) | 0 |
| 🟢 Improvement (polish) | 0 |
| **Total findings** | **0** |

---

## Scan Results

> Paste output from `python scripts/scan.py --path ./project` here, or summarize the automated findings.

```
[Paste scan output here]
```

---

## Critical Findings 🔴

> These MUST be resolved before submitting. High probability of rejection.

---

### [C-01] [Finding Title]

| Field | Value |
|---|---|
| **Guideline** | [e.g., Apple HIG – Touch Targets] |
| **Location** | [File path and line number] |
| **Platform** | iOS / Android / Both |

**Problem:**
[Clear description of what is wrong and why it will cause rejection.]

**Evidence:**
```
[Code snippet, screenshot reference, or element description]
```

**Fix:**
[Specific, actionable fix. Include code example if relevant.]

```[language]
// Example fix
```

---

### [C-02] [Finding Title]

*Repeat C-01 structure for each critical finding.*

---

## Important Findings 🟡

> These should be fixed before submission. Moderate rejection risk and/or significant UX degradation.

---

### [I-01] [Finding Title]

| Field | Value |
|---|---|
| **Guideline** | |
| **Location** | |
| **Platform** | |

**Problem:**

**Evidence:**
```

```

**Fix:**

---

### [I-02] [Finding Title]

*Repeat I-01 structure for each important finding.*

---

## Improvement Suggestions 🟢

> No rejection risk, but recommended for quality, polish, and better store ratings.

---

### [G-01] [Finding Title]

| Field | Value |
|---|---|
| **Guideline** | |
| **Location** | |
| **Platform** | |

**Problem:**

**Fix:**

---

## Pre-Submission Checklist

Complete before each store submission.

### App Store (iOS)

**Technical**
- [ ] Built with iOS 26 SDK (required after April 28, 2026)
- [ ] Tested on physical device
- [ ] Zero crashes on launch and primary flows
- [ ] Zero placeholder content
- [ ] `PrivacyInfo.xcprivacy` included
- [ ] All `NSUsageDescription` strings filled
- [ ] Demo credentials in App Review Notes
- [ ] Backend services live during review
- [ ] Account deletion flow implemented

**Design**
- [ ] Dark Mode supported or explicitly forced Light Mode
- [ ] Dynamic Type supported
- [ ] Touch targets ≥ 44×44pt
- [ ] Safe Area respected
- [ ] Swipe-to-back not blocked

**Privacy & Age Rating**
- [ ] Privacy Nutrition Labels filled and consistent with app behavior
- [ ] Privacy Policy URL working (in listing and inside app)
- [ ] Age rating questionnaire completed (new 2026 system: 4+, 9+, 13+, 16+, 18+)
- [ ] AI features factored into age rating

**Monetization**
- [ ] All digital content uses StoreKit IAP
- [ ] Restore Purchases button implemented
- [ ] Subscription terms clearly disclosed

**Metadata**
- [ ] Screenshots reflect current version
- [ ] App icon does not copy another developer's brand (Guideline 4.1c)
- [ ] Support URL functional

---

### Google Play (Android)

**Technical**
- [ ] targetSdkVersion = 35 (Android 15)
- [ ] Google Play Billing Library 7.0.0+
- [ ] Build format: `.aab`
- [ ] 64-bit binaries included
- [ ] Tested on physical device
- [ ] Zero crashes, zero ANRs
- [ ] Edge-to-edge implemented
- [ ] Back gesture works on all screens (`OnBackPressedDispatcher`)

**Privacy**
- [ ] Data Safety Form filled and consistent with app + SDK behavior
- [ ] Privacy Policy URL in listing and inside app
- [ ] Runtime permissions requested in context
- [ ] Photo Picker API used for media access

**Monetization**
- [ ] All digital content uses Google Play Billing 7.0.0+
- [ ] Subscription terms clearly disclosed

**UGC (if applicable)**
- [ ] Report button on all content items
- [ ] Block user button on all profiles
- [ ] CSAE compliance declaration (required Jan 2026)

**Metadata**
- [ ] Title ≤ 30 characters
- [ ] Content Rating Questionnaire answered honestly

---

## Platform Comparison (Cross-platform apps)

> Only complete this section if the app targets both iOS and Android.

| Behavior | iOS | Android | Status |
|---|---|---|---|
| Back navigation | Swipe-from-left-edge | System back gesture / button | ✅ / ❌ / ⚠️ |
| Navigation pattern | Tab Bar + Nav Stack | Bottom Nav + Back Stack | |
| Bottom action menu | Action Sheet | Modal Bottom Sheet | |
| Toggle component | UISwitch | Material Switch | |
| Font family | SF Pro | Roboto / Google Sans | |
| Minimum touch target | 44pt | 48dp | |
| Dark Mode support | | | |
| Accessibility screen reader | VoiceOver | TalkBack | |

---

## Sensitive Category Notes

*Complete only if applicable.*

### [ ] Children / COPPA / LGPD Minors
- [ ] No third-party ad SDKs in Kids category
- [ ] No user tracking
- [ ] Parental gate for purchases
- [ ] COPPA-compliant Privacy Policy

### [ ] Health / Medical
- [ ] Disclaimer present: "not a substitute for medical advice"
- [ ] No unverified diagnostic claims

### [ ] Finance
- [ ] APR disclosed (max 36%)
- [ ] No guaranteed return claims
- [ ] Local regulatory compliance checked

### [ ] AI Generative
- [ ] AI disclosure visible to users
- [ ] Content reporting mechanism implemented
- [ ] Age gate for adult content generation
- [ ] AI features factored into age rating

---

## Recommended Action Plan

| Priority | Finding | Owner | Effort | Status |
|---|---|---|---|---|
| P0 | [Critical finding] | [Dev] | [Xs] | 🔴 Open |
| P0 | [Critical finding] | [Dev] | [Xs] | 🔴 Open |
| P1 | [Important finding] | [Dev] | [Xs] | 🟡 Open |
| P2 | [Improvement] | [Dev] | [Xs] | 🟢 Backlog |

---

## Appendix

### Scanner Command Used
```bash
python scripts/scan.py --path ./[project] --platform [ios|android|both] --output findings.json
```

### References
- Apple HIG: https://developer.apple.com/design/human-interface-guidelines/
- Apple App Store Guidelines: https://developer.apple.com/app-store/review/guidelines/
- Apple Upcoming Requirements: https://developer.apple.com/news/upcoming-requirements/
- Material Design 3: https://m3.material.io/
- Google Play Policy Center: https://play.google.com/about/developer-content-policy/
- Google Play Target API Requirements: https://developer.android.com/google/play/requirements/target-sdk
- WCAG 2.1 AA: https://www.w3.org/WAI/WCAG21/quickref/
