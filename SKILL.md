---
name: mobile-hig-audit
description: >
  Audits mobile app UI, code, and flows against Apple Human Interface Guidelines (HIG) and
  Android Material Design 3 guidelines, with a focus on minimizing App Store and Google Play
  rejection risk. Use this skill WHENEVER the user asks to audit, review, validate, or check
  a mobile app, UI component, navigation flow, screen design, or any visual/interaction element
  in an iOS/Android context — even if they don't explicitly mention "HIG" or "guidelines".
  Also triggers for: "will my app get rejected", "is this compliant", "what should I fix before
  submitting", "review my app code", or any pre-submission checklist request.
  Updated for 2026: iOS 26 SDK requirements (April 2026), Android API level 35 mandate,
  new App Store age rating system, and Google Play CSAE policy.
---

# Mobile HIG Audit

Audit mobile apps against Apple HIG and Android Material Design 3, covering UX/UI quality
and store submission policies. Goal: minimize rejection risk and elevate interface quality.

---

## Step 1 — Establish Scope

Before auditing, confirm:
- **Platforms**: iOS only / Android only / Both
- **Input provided**: Code, screenshots, text description, user flow
- **App category**: Standard consumer app / Children / Health / Finance / GovTech / AI generative
  (sensitive categories have additional rules — see `references/store-policies.md#sensitive`)
- **Monetization**: Does the app sell digital content or subscriptions in-app?
- **UGC**: Does the app allow users to post content (text, images, video)?

If input is **code**, run the scanner first:
```
python scripts/scan.py --path <project_root> [--platform ios|android|both]
```
See `scripts/scan.py` for details. Use scanner output to prioritize audit areas.

---

## Step 2 — Load References

| File | When to read |
|---|---|
| `references/ios-hig.md` | iOS support or App Store submission |
| `references/android-guidelines.md` | Android support or Google Play submission |
| `references/store-policies.md` | Submission checklists, policies, sensitive categories |

For full cross-platform audits, read all three.

---

## Step 3 — Run the Audit

### Scoring
Rate the app **0–10** per category. Target is 10/10. Always report current score and what would be needed to reach 10.

| Score | Meaning |
|---|---|
| 0–3 | Broken / multiple critical violations |
| 4–6 | Functional but significant gaps |
| 7–8 | Mostly compliant, minor issues |
| 9–10 | Polished, store-ready |

### Quick Diagnostic (answer before deep audit)
| Question | If "No" → Action |
|---|---|
| Do layouts respect safe areas on all device sizes? | Audit every screen on SE and Pro Max |
| Are all touch targets ≥ 44pt (iOS) / 48dp (Android)? | Increase tap areas with minWidth/minHeight |
| Does the app fully work in Dark Mode? | Replace hardcoded colors with semantic tokens |
| Does text scale with Dynamic Type / font scaling? | Use semantic text styles / sp units |
| Can a VoiceOver/TalkBack user complete every task? | Add labels, hints, values to all interactive elements |
| Are navigation patterns native to the platform? | Replace hamburger with Tab Bar (iOS) / Bottom Nav (Android) |
| Does the back gesture work correctly? | iOS: swipe-from-left not blocked; Android: OnBackPressedDispatcher |
| Is there a privacy policy link inside the app? | Add to Settings or onboarding |

### Organize findings by severity:

### 🔴 CRITICAL — High rejection probability
Direct violation of mandatory guidelines or store policies. Must fix before submission.

### 🟡 IMPORTANT — Moderate risk / degraded UX
Deviation from recommended guidelines. May cause rejection depending on reviewer; definitely
degrades user experience.

### 🟢 IMPROVEMENT — Polish and best practices
Not a rejection risk, but elevates quality and user perception.

---

## Step 4 — Report Format

For each finding, use this structure:
```
[SEVERITY] Category — Finding Title
  Guideline:  [e.g., Apple HIG – Touch Targets | Google Play Policy 4.1 | Material Design 3 – Navigation]
  Problem:    Clear description of what is wrong
  Evidence:   Quote or reference to the specific code/screen/element
  Fix:        How to resolve it
```

Generate the full report using the template at `templates/audit-report.md`.

---

## Audit Categories

### A. Store Policies (highest rejection risk)
→ See `references/store-policies.md`
Covers: privacy, permissions, monetization, UGC, prohibited content, metadata.

### B. iOS — Design & UX
→ See `references/ios-hig.md`
Covers: navigation, native components, touch targets, typography, Dark Mode, safe areas, accessibility.

### C. Android — Design & UX
→ See `references/android-guidelines.md`
Covers: Material Design 3, gestures (Predictive Back), edge-to-edge, type scale, accessibility.

### D. Cross-Platform Consistency
When auditing apps targeting both platforms, additionally check:

- **Platform-specific gestures**: swipe-back (iOS left edge) vs Android back gesture — both must work natively
- **Navigation patterns**: Tab Bar + Nav Stack (iOS) vs Bottom Navigation + Back Stack (Android)
- **Component fidelity**: No iOS-only components on Android (ActionSheet → BottomSheet) and vice versa (no FAB on iOS without justification)
- **Typography**: Don't force SF Pro on Android or Roboto on iOS
- **Back button behavior**: Android always needs a working back action; iOS should not block system swipe

---

## Sensitive Categories — Extra Rules

If the app falls into any category below, read `references/store-policies.md#sensitive` carefully:

| Category | Key risks |
|---|---|
| Children (< 13) | COPPA, third-party ads/SDKs banned, parental gates required |
| Health / Medical | Disclaimers mandatory, no unverified diagnostic claims |
| Finance | Credentialing, APR caps (36% max), no guaranteed return claims |
| GovTech | WCAG 2.1 AA mandatory, citizen data privacy |
| AI Generative | Disclosure required, content reporting mechanism, age rating impact |
| Creator / UGC | Age restriction mechanism required for content exceeding age rating (2026) |
