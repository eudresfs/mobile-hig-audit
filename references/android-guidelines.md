# Android — Material Design 3 + Google Play Guidelines (2026)

> Sources: https://m3.material.io/ and https://developer.android.com/distribute/play-policies
> **Critical 2026 update**: New apps/updates must target **Android 15 (API level 35)** since Aug 31, 2025.
> Google Play Billing Library **7.0.0+** required.

---

## Table of Contents
1. [Navigation & Structure](#navigation)
2. [Touch Targets & Gestures](#touch)
3. [Typography — Material Type Scale](#typography)
4. [Material Design 3 Components](#components)
5. [Layout & Adaptability](#layout)
6. [Theming, Dark Mode & Dynamic Color](#theming)
7. [Accessibility](#accessibility)
8. [Permissions & Privacy](#privacy)
9. [Google Play Billing](#billing)
10. [Target API Level & Technical Requirements](#technical)

---

## 1. Navigation & Structure {#navigation}

### Recommended Patterns (Material Design 3)
- **Bottom Navigation Bar**: For 3–5 primary destinations. Dominant pattern in modern Android.
- **Navigation Drawer**: For apps with many sections (>5). Can coexist with Bottom Nav for sub-sections.
- **Top App Bar**: For screen title + contextual actions.
- **Back Stack**: Android manages the native back stack. Respect the back button/gesture behavior.

### Back Gesture — Critical Since Android 13, Mandatory Since Android 15
- **Android 13+**: Introduced **Predictive Back** gesture with visual preview
- **Android 15+**: Swipe back gesture is **mandatory** — apps that intercept without proper handling are penalized
- Do not use the deprecated `onBackPressed()` — use `OnBackPressedDispatcher` instead
- Dialogs and bottom sheets must close when the back gesture is triggered

### Anti-patterns
- Using a "<" (iOS-style) back icon instead of Android native back arrow
- Removing the back button without justification
- FAB as the sole means of primary navigation
- Multiple FABs on the same screen

---

## 2. Touch Targets & Gestures {#touch}

### Minimum Sizes
- **Touch target minimum**: 48×48dp (density-independent pixels)
- Minimum spacing between targets: 8dp
- Clickable icon areas in toolbars: at least 48×48dp even if the icon itself is smaller

### Gesture Navigation (Android 10+)
- Apps must work with **gesture navigation** (no navigation buttons)
- Content must not sit behind system bars without proper `WindowInsets` handling

### Edge-to-Edge (Required Android 15+)
Since Android 15, apps must implement edge-to-edge layout:
```kotlin
// Enable edge-to-edge
WindowCompat.setDecorFitsSystemWindows(window, false)

// Apply insets to prevent content overlap
ViewCompat.setOnApplyWindowInsetsListener(view) { v, insets ->
    val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
    v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
    insets
}
```

---

## 3. Typography — Material Type Scale {#typography}

### Material Design 3 Type Scale
```
Display Large    57sp  Regular
Display Medium   45sp  Regular
Display Small    36sp  Regular

Headline Large   32sp  Regular
Headline Medium  28sp  Regular
Headline Small   24sp  Regular

Title Large      22sp  Regular
Title Medium     16sp  Medium
Title Small      14sp  Medium

Label Large      14sp  Medium
Label Medium     12sp  Medium
Label Small      11sp  Medium

Body Large       16sp  Regular  ← Default for content
Body Medium      14sp  Regular
Body Small       12sp  Regular
```

### Font Rules
- Default: **Roboto** / **Google Sans**
- Custom fonts are allowed via downloadable fonts or assets
- Text size must use `sp` (scale-independent pixels) — **never `dp` or `px` for text**
- Respect user font scaling (accessibility setting)

---

## 4. Material Design 3 Components {#components}

Use the **Material Components for Android** (MDC) library or **Jetpack Compose Material3**.

| Component | Use |
|---|---|
| `Button` (Filled, Outlined, Text, Elevated, Tonal) | Primary and secondary actions |
| `FloatingActionButton` | Primary action on screen (1 per screen max) |
| `ExtendedFAB` | FAB with text label |
| `NavigationBar` | Primary navigation (Bottom Nav) |
| `NavigationDrawer` | Side navigation |
| `TopAppBar` (Small, Medium, Large, CenterAligned) | Screen header |
| `BottomSheet` (Standard, Modal) | Secondary content |
| `Chip` (Assist, Filter, Input, Suggestion) | Filters and tags |
| `Card` (Elevated, Filled, Outlined) | Content containers |
| `TextField` (Outlined, Filled) | Text inputs |
| `Switch` | Boolean toggle |
| `Slider` | Continuous value selection |
| `DatePicker` / `TimePicker` | Date/time selection |
| `Snackbar` | Temporary non-blocking feedback |
| `Dialog` | Confirmations and alerts |

### Do Not Mix Platform Components
- Do not use iOS `ActionSheet` on Android — use `ModalBottomSheet` or `DropdownMenu`
- Do not replicate iOS `UISwitch` visuals — use Material `Switch`
- Do not use iOS-style transition animations on Android

---

## 5. Layout & Adaptability {#layout}

### Window Size Classes (Required for Tablets)
Material Design 3 defines 3 breakpoints:
```
Compact   < 600dp    phones in portrait
Medium    600–840dp  tablets, foldables, phones in landscape
Expanded  > 840dp    large tablets, open foldables
```

Apps supporting tablets must use adaptive layouts per window size class.

### Layout Rules
- Use `ConstraintLayout` or Compose responsive layouts
- Never use hardcoded `px` dimensions — always `dp`
- Scrollable containers for long content
- Support landscape orientation for content apps

### Foldables (Samsung Fold, etc.)
- Test on Foldable emulator
- Use `WindowManager` API to detect device posture (folded/unfolded)
- Content must not break during the fold/unfold transition

---

## 6. Theming, Dark Mode & Dynamic Color {#theming}

### Dark Mode
- Support Dark Mode **or** explicitly set `android:forceDarkAllowed="false"`
- Use semantic color attributes (`?attr/colorSurface`, `?attr/colorOnSurface`) — never hardcoded RGB
- Test the full app in Dark Mode before submitting

### Dynamic Color (Material You — Android 12+)
- The system extracts a palette from the user's wallpaper
- To support it: use `MaterialTheme` color tokens without hardcoding
- Optional, but apps that implement it score higher in perceived quality on modern Android

### Material 3 Color Roles
```
Primary / OnPrimary / PrimaryContainer / OnPrimaryContainer
Secondary / OnSecondary / SecondaryContainer / OnSecondaryContainer
Tertiary / OnTertiary / TertiaryContainer / OnTertiaryContainer
Error / OnError / ErrorContainer / OnErrorContainer
Background / OnBackground
Surface / OnSurface / SurfaceVariant / OnSurfaceVariant
Outline / OutlineVariant
```

---

## 7. Accessibility {#accessibility}

### TalkBack (Screen Reader)
- All interactive elements need `contentDescription`
- Informational images need `contentDescription`; decorative images: `contentDescription=""` or `importantForAccessibility="no"`
- Logical focus order: keyboard/TalkBack navigation must make sense

### Minimum Requirements
- **Contrast**: WCAG AA minimum (4.5:1 normal text, 3:1 large text)
- **Font scaling**: Respect the user's `fontScale` — use `sp` for text, never `dp` or `px`
- **Touch targets**: 48×48dp minimum
- **Reduce Motion**: Respect `ANIMATOR_DURATION_SCALE` and `TRANSITION_ANIMATION_SCALE`

### Google Play Accessibility Enforcement (2024+)
Google Play has increased accessibility scrutiny. Apps with critical TalkBack failures have a higher likelihood of rejection.

---

## 8. Permissions & Privacy {#privacy}

### Critical Rules (Guaranteed Rejection if Violated)

1. **Only request permissions necessary for stated functionality** — unjustified permissions → rejection.
2. **Runtime permissions**: Request in context of use, not on launch.
3. **Rationale required**: Show explanation before requesting permission. Use `shouldShowRequestPermissionRationale()`.
4. **Data Safety Form**: Fill out correctly in Google Play Console — what the app collects, uses, and shares. Inconsistency between the form and actual behavior → rejection.
5. **SDK data declarations (2024+)**: Analytics and ad SDKs must have privacy declarations. Google cross-references SDK behavior with declarations.

### Sensitive Permissions (Extra Review Scrutiny)
```
READ_CONTACTS / WRITE_CONTACTS
ACCESS_FINE_LOCATION / ACCESS_BACKGROUND_LOCATION
READ_CALL_LOG / WRITE_CALL_LOG
READ_SMS / SEND_SMS / RECEIVE_SMS
CAMERA
RECORD_AUDIO
MANAGE_EXTERNAL_STORAGE (requires Special App Access justification)
```

### Background Location — Special Attention
`ACCESS_BACKGROUND_LOCATION` requires an explicit justification approved by Google Play. Apps requesting background location without a clear use case are rejected.

### Photo Picker API (Android 13+ — Required for Media Access)
Since Android 15, apps must use the **Photo Picker API** instead of requesting broad gallery permissions (`READ_EXTERNAL_STORAGE` / `READ_MEDIA_IMAGES`).

### Privacy Policy
- Privacy Policy URL required in Google Play Console listing
- Link to Privacy Policy must be accessible inside the app
- For children's apps: must comply with COPPA

---

## 9. Google Play Billing {#billing}

### Critical Rules (Guaranteed Rejection)

1. **All digital content/functionality must use Google Play Billing** — using external payment gateways to unlock in-app features is prohibited
2. **Billing Library 7.0.0+** required for new apps and updates (since August 2025)
3. Subscriptions must clearly show: price, period, auto-renewal, and cancellation method
4. Subscription management link must be accessible inside the app
5. Apps directing users to purchase outside the app for digital content → rejection

### Billing Exceptions (Do Not Require Google Play Billing)
- Physical goods (e-commerce, food delivery)
- Services delivered outside the app
- B2B apps with payment entirely outside the app context
- Apps that sell exclusively on other platforms

---

## 10. Target API Level & Technical Requirements {#technical}

### Target API Level (Critical — Auto-Rejection if Non-Compliant)

| Type | Requirement (2025–2026) |
|---|---|
| New apps & updates | API level 35 (Android 15) — required since Aug 31, 2025 |
| Existing apps (no update) | API level 34 minimum to remain visible to Android 15+ users |
| Wear OS / Android TV | API level 34 minimum |

> ⚠️ Always verify current requirements at: https://developer.android.com/google/play/requirements/target-sdk

### Android 15 Behavior Changes (Targeting API 35)
- **Foreground services**: `dataSync` operations limited to 6 hours per 24-hour period — app must handle `onTimeout()`
- **Photo Picker**: Must use the Photo Picker API instead of broad storage permissions
- **Background location**: Multi-step approval process including manual activation in system settings
- **Edge-to-edge**: Enforced system-wide — apps must handle `WindowInsets` correctly

### App Bundle (.aab) Required
- Google Play requires `.aab` (Android App Bundle) for new apps — `.apk` only accepted for sideloading

### Common Technical Rejection Causes
- **Crash on launch**: Test on physical devices, not just emulator
- **ANR (Application Not Responding)**: Heavy operations on the main thread
- **Placeholder content**: Incomplete app → rejection
- **Demo credentials**: Provide in submission form if app has login
- **64-bit required**: Apps with native code must include 64-bit binaries
- **16KB page size**: Native apps must be compiled with 16KB page size alignment (enforced 2025)
