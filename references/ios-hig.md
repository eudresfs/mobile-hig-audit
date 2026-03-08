# iOS HIG — Apple Human Interface Guidelines (2026)

> Source: https://developer.apple.com/design/human-interface-guidelines/
> Store guidelines: https://developer.apple.com/app-store/review/guidelines/
> **Critical 2026 update**: Apps uploaded after **April 28, 2026** must be built with
> **iOS 26 & iPadOS 26 SDK** (Xcode for iOS 26) or will be rejected.

---

## Table of Contents
1. [Navigation & Structure](#navigation)
2. [Touch Targets & Gestures](#touch)
3. [Typography & Legibility](#typography)
4. [Native Components](#components)
5. [Adaptability & Layout](#layout)
6. [Dark Mode & Theming](#dark-mode)
7. [Accessibility](#accessibility)
8. [Permissions & Privacy](#privacy)
9. [In-App Purchase (IAP)](#iap)
10. [Technical Quality](#technical)

---

## 1. Navigation & Structure {#navigation}

### iOS Layout Region Dimensions
| Region | Height | Notes |
|---|---|---|
| Status Bar | 59pt | Always respected — never place content here |
| Navigation Bar (standard) | 44pt | Back button + title + actions |
| Navigation Bar (large title) | 96–102pt | Collapses to 44pt on scroll |
| Tab Bar | 49pt | Translucent with blur |
| Home Indicator | 34pt inset | System gesture area — no interactive content |
| Content margin | 16–20pt | Standard horizontal padding from edges |
| Spacing grid | 8pt base | Use multiples: 8, 16, 24, 32, 40pt |

### Required Patterns
- **Tab Bar**: Use for 2–5 primary sections. Tabs must always be visible and never change content based on app state.
  - Tab labels must be **single words**: "Home", "Search", "Profile" — not "My Profile" or "Search Results"
  - Use SF Symbols: filled variant for selected tab, outline for unselected
- **Navigation Bar**: For depth hierarchy. Back button must always be present when a parent level exists.
  - **Back button text = the previous screen's title**, not "Back". If the title is too long, truncate or use just "<".
- **Modals**: Use ONLY for tasks requiring an explicit user decision. Never use for primary navigation.
- **Swipe-to-back**: Never block the left-edge swipe gesture (UINavigationController default). Blocking this is a frequent rejection cause.
- **NavigationStack**: Use `NavigationStack` (SwiftUI) — `NavigationView` is deprecated since iOS 16 and causes layout bugs.

### Anti-patterns → Rejection Risk
- Custom navigation bar that removes the Back button without a substitute
- Tabs that change position or disappear based on state
- Modal with no clear dismiss action (no X or Cancel button)
- App with gesture-only navigation and no button fallbacks
- Multiple stacked modals
- Hamburger/drawer menus — iOS users expect tab bars; drawers hide navigation and reduce discoverability

---

## 2. Touch Targets & Gestures {#touch}

### Minimum Sizes
- **Touch target minimum**: 44×44pt (points — not pixels)
- Visual element may be smaller, but the tappable area must be at least 44pt
- Minimum spacing between interactive elements: 8pt

### Gestures
- Do not override system gestures (edge swipe, pinch-to-zoom, etc.)
- Custom gestures must have a button/visual alternative
- Long press is acceptable for secondary actions but never the only path to a primary feature

### Safe Areas
- Respect `safeAreaInsets` — interactive content must never sit behind home indicator or notch
- **Dynamic Island** (iPhone 14 Pro+): Do not place critical content in the sensor region

---

## 3. Typography & Legibility {#typography}

### Font
- Default: **SF Pro** (iOS system font). Apple rejects apps with serious legibility problems.
- **Dynamic Type support is required**: App must reflow correctly when the user increases font size in Settings.
- Minimum legible size: 11pt. Never use text below 11pt for essential content.

### iOS Text Styles (Type Hierarchy)
```
Large Title   34pt  Bold
Title 1       28pt  Regular
Title 2       22pt  Regular
Title 3       20pt  Regular
Headline      17pt  Semibold
Body          17pt  Regular   ← Default for content
Callout       16pt  Regular
Subhead       15pt  Regular
Footnote      13pt  Regular
Caption 1     12pt  Regular
Caption 2     11pt  Regular
```

### Additional Typography Rules
- **Line height**: minimum 1.3× font size for body text
- **Line length**: 35–50 characters per line on mobile. Longer lines reduce readability.
- **Alignment**: always left-aligned (LTR). Never justify text on mobile.
- **Secondary text**: `Color(.secondaryLabel)` renders at ~60% opacity automatically.
- **Custom spacing that scales with Dynamic Type**: use `@ScaledMetric`:
  ```swift
  @ScaledMetric(relativeTo: .body) var rowPadding: CGFloat = 16
  ```
- **Detect Dynamic Type size** to switch layouts at accessibility sizes:
  ```swift
  @Environment(\.dynamicTypeSize) var typeSize
  if typeSize.isAccessibilitySize { VStack { ... } } else { HStack { ... } }
  ```

### Contrast
- WCAG AA minimum: 4.5:1 for normal text, 3:1 for large text (>18pt or >14pt bold)
- Use semantic colors (`UIColor.label`, `UIColor.secondaryLabel`) instead of hardcoded RGB values to automatically support Dark Mode

---

## 4. Native Components {#components}

Apple favors apps using standard UIKit/SwiftUI components. Custom components increase rejection risk for inconsistency.

| Component | Use case |
|---|---|
| `UITableView` / `List` | Vertical scrolling lists |
| `UICollectionView` / `LazyVGrid` | Grids and complex layouts |
| `UINavigationController` | Page hierarchy |
| `UITabBarController` | Primary navigation |
| `UIAlertController` | Alerts and confirmations |
| `UIActionSheet` / `confirmationDialog` | Action menus |
| `UISwitch` | Boolean toggle |
| `UIStepper` | Numeric increment/decrement |
| `UIDatePicker` | Date/time selection |
| `UISearchBar` | Search |

### Icons
- Use **SF Symbols** whenever possible (available since iOS 13)
- SF Symbols automatically adapt to Dynamic Type and support multicolor rendering
- Custom icons must be visually consistent in weight with SF Symbols if mixed

### Three-Level Background Hierarchy
Use layered backgrounds to create depth — never hardcode white/black:
```
systemBackground           → primary surface (top-level views)
secondarySystemBackground  → cards, grouped content within primary
tertiarySystemBackground   → elements nested inside grouped content
```

### Skeleton / Loading States
Use skeleton views that match the final layout — never block the entire screen with a spinner:
```swift
// Correct: skeleton matching content layout
ForEach(0..<5) { _ in
    ItemRow()
        .redacted(reason: .placeholder)
}

// Wrong: full-screen spinner
ProgressView("Loading...")  // Blocks entire view, feels frozen
```

### Handling System Interruptions (scenePhase)
Save state and pause on interruptions (calls, Siri, app switcher):
```swift
@Environment(\.scenePhase) var scenePhase
.onChange(of: scenePhase) { _, newPhase in
    switch newPhase {
    case .active:     resumeActivity()
    case .inactive:   pauseActivity()
    case .background: saveState()
    @unknown default: break
    }
}
```

### Animations
- Keep transition animations **under 300ms**. Longer animations trigger motion sickness in vestibular-sensitive users.
- **Always respect Reduce Motion**: check `@Environment(\.accessibilityReduceMotion)` before playing decorative animations.
- Haptics: **call `.prepare()` before triggering** to minimize latency. Reserve haptics for confirmations and errors — not every interaction. Overuse is annoying and drains battery.
  ```swift
  let generator = UIImpactFeedbackGenerator(style: .medium)
  generator.prepare()
  generator.impactOccurred()
  ```

---

## 5. Adaptability & Layout {#layout}

### Screen Size Support (2026)
App must work correctly on:
- iPhone SE (4.7") — smallest current screen
- iPhone 16 Pro Max (6.9") — largest current screen
- iPad (if supported) — layout must adapt, not merely scale

### Rules
- Use Auto Layout / SwiftUI layout system — no hardcoded frames
- Support both portrait and landscape (unless justified, e.g., games, camera)
- Safe Area required on all edges
- Scroll views for content that may overflow the screen

### iPad — Split View
- If the app supports iPad, it must respond correctly to Split View (33%, 50%, 66%)
- Apple rejects iPad apps that don't support multitasking without a clear justification

---

## 6. Dark Mode & Theming {#dark-mode}

### Required since iOS 13
- App must support Dark Mode **or** explicitly force Light Mode via `UIUserInterfaceStyle = Light` in Info.plist
- Use **semantic colors** (`UIColor.systemBackground`, `UIColor.label`) — never hardcoded RGB in UIColor
- Images and icons must have Dark Mode variants in Asset Catalog (Appearance variants)

### Common Failures
- Black text (#000) on a background that becomes white in Dark Mode → invisible text
- PNG images with white backgrounds that look wrong in Dark Mode
- Hardcoded gray borders/dividers that don't adapt

---

## 7. Accessibility {#accessibility}

Apple actively reviews accessibility. Apps with serious failures may be rejected.

### WCAG Compliance Levels
- **Level A**: minimum — basic accessibility (covered by iOS defaults + basic labels)
- **Level AA**: required — contrast 4.5:1, Dynamic Type, no keyboard traps ← **App Store baseline**
- **Level AAA**: ideal for GovTech / public service apps

### VoiceOver
- Every interactive element must have a descriptive `accessibilityLabel`
- Informational images need an `accessibilityLabel`; decorative images must be marked `isAccessibilityElement = false` (or `.accessibilityHidden(true)` in SwiftUI)
- Reading order must follow logical sequence

**Writing style for labels and hints:**
- **Labels**: write as **nouns** describing the element — "Favorite", "Close", "Share button"
- **Hints**: write as **actions** describing what happens — "Adds to your favorites", "Closes this screen"
- **Values**: use `.accessibilityValue` for current state — "On", "3 of 5", "75%"
- **Grouping**: use `.accessibilityElement(children: .combine)` to merge related elements (avatar + name) into a single VoiceOver item

```swift
// Label + hint + value example
Slider(value: $volume)
    .accessibilityLabel("Volume")
    .accessibilityValue("\(Int(volume * 100))%")
    .accessibilityHint("Adjusts playback volume")
```

### Assistive Access (iOS 17+ — Often Missed)
Assistive Access is a cognitive accessibility mode for users with intellectual disabilities. If your app may be used by this audience:
- Test the app in Assistive Access mode (Settings > Accessibility > Assistive Access)
- Simplify options visible in Assistive Access — complex UIs need a simplified variant
- App Store may factor Assistive Access support into review for relevant categories (education, health, GovTech)

### Minimum Requirements
- **Color contrast**: 4.5:1 minimum (WCAG AA)
- **Dynamic Type**: Support all sizes including Accessibility sizes — test at the maximum setting
- **Reduce Motion**: Respect `UIAccessibility.isReduceMotionEnabled` — do not force animations when this setting is enabled
- **Touch targets**: 44×44pt minimum
- **Increase Contrast**: provide higher-contrast color variants — detect with `@Environment(\.colorSchemeContrast)`

### Anti-Rationalization
| Thought | Reality |
|---|---|
| "I'll add VoiceOver labels after the feature is done" | Accessibility is foundational, not polish. Retrofitting is 3× harder. |
| "My users don't need accessibility" | 1 in 7 people worldwide has a disability. Plus: VoiceOver while driving, large text in sunlight. |
| "Dynamic Type just needs `.scaledFont`" | Dynamic Type has 7 common layout violations — test at largest accessibility size. |
| "Color contrast looks fine to me" | Visual assessment is unreliable. Use Xcode's Accessibility Inspector to measure ratios. |

---

## 8. Permissions & Privacy {#privacy}

### Critical Rules (Guaranteed Rejection if Violated)

1. **Always show purpose before the system prompt**: Users must understand WHY the app needs a permission before iOS shows the native dialog. Add a "pre-permission" screen with a clear explanation.

2. **Usage Description Strings required in Info.plist**: Every permission needs a clear descriptive string. Generic strings ("we need access") are a rejection cause.
   ```
   NSCameraUsageDescription
   NSLocationWhenInUseUsageDescription
   NSPhotoLibraryUsageDescription
   NSMicrophoneUsageDescription
   NSContactsUsageDescription
   NSCalendarsUsageDescription
   NSHealthShareUsageDescription
   NSHealthUpdateUsageDescription
   ```

3. **Request permissions only when needed**: Do not request camera on launch if camera is only used in a specific flow.

4. **Privacy Nutrition Labels**: Fill out correctly in App Store Connect. Inconsistency between declared labels and actual app behavior → rejection.

5. **Privacy Manifest required (since May 2024, enforced in 2025)**: Apps using APIs that access user data must include `PrivacyInfo.xcprivacy` declaring the purpose of use. This applies to third-party SDKs as well.

6. **Account deletion required**: Apps that allow account creation must provide an in-app account deletion flow (enforced since 2022).

### Data Collection
- Privacy Policy must be accessible in both the App Store listing and inside the app (e.g., in Settings)
- Do not collect data not declared in the Privacy Nutrition Label
- Third-party SDKs: verify they have Privacy Manifests

---

## 9. In-App Purchase (IAP) {#iap}

### Critical Rules (Guaranteed Rejection)

1. **All digital content/functionality must use StoreKit IAP** — no external payment processing to unlock in-app features
2. **"Restore Purchases" button required** for apps with non-consumable IAP or subscriptions
3. Subscription apps must clearly show: price, duration, auto-renewal, and how to cancel
4. Do not use the word "free" if basic use requires paid IAP without a real free tier
5. Apps that direct users to purchase outside the app (website) to bypass IAP → rejection

### 2026 Update — US Storefront External Links
- Following a US court ruling, apps on the US App Store storefront **may** include external purchase links
- This applies to the **US storefront only** — all other countries still require StoreKit IAP for digital content
- Guidelines 3.1.1 and 3.1.3 have been updated — verify current language at developer.apple.com

### IAP Exceptions (Do not require StoreKit)
- Purchase of physical goods (e-commerce, food delivery)
- Services rendered outside the app (ride-hailing, service professionals)
- Donations to nonprofits (with restrictions)

---

## 10. Technical Quality {#technical}

### App Icon — 2026
- Export as 1024×1024px square — iOS applies the squircle mask automatically
- **iOS 18+**: Provide 3 icon variants in Asset Catalog:
  - `Any Appearance` (original)
  - `Dark` — lower brightness, higher saturation
  - `Tinted` — monochrome version (iOS applies system tint)
- Corner radius formula (for design mockups): `side × 0.222` with 61% corner smoothing
- Avoid text in the icon — it doesn't scale
- Never imitate icons of other apps or well-known brands (Guideline 4.1c)

### SDK Requirements (2026)
- **After April 28, 2026**: Must be built with **iOS 26 & iPadOS 26 SDK** or later
- Check current Xcode version requirement at developer.apple.com/news/upcoming-requirements/
- Deprecated APIs generate warnings; removed APIs cause rejection

### Age Rating System (2026 — New)
- Updated system: **4+, 9+, 13+, 16+, 18+** (added 13+, 16+, 18+ granularity)
- All apps must respond to the new age rating questionnaire (deadline was January 31, 2026)
- **AI assistants and chatbot features** must be factored into the age rating — frequency of sensitive content generated by AI affects the rating

### Common Technical Rejection Causes
- **Crash on launch**: Auto-rejection. Test on physical devices, not just simulator.
- **Crashes in primary flows**: Test all critical paths before submitting.
- **Placeholder content**: Lorem ipsum text, test images, non-functional buttons → rejection for incomplete app.
- **Demo credentials**: If the app has login, provide test user/password in App Review Notes.
- **Broken links**: All links (terms, privacy policy, support) must work at review time.
- **Region-locked functionality**: If the app only works in certain regions, explain in App Review Notes.
- **Empty or broken backend**: Backend services must be live and accessible during review.
