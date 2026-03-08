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

### Required Patterns
- **Tab Bar**: Use for 2–5 primary sections. Tabs must always be visible and never change content based on app state.
- **Navigation Bar**: For depth hierarchy. Back button must always be present when a parent level exists.
- **Modals**: Use ONLY for tasks requiring an explicit user decision. Never use for primary navigation.
- **Swipe-to-back**: Never block the left-edge swipe gesture (UINavigationController default). Blocking this is a frequent rejection cause.

### Anti-patterns → Rejection Risk
- Custom navigation bar that removes the Back button without a substitute
- Tabs that change position or disappear based on state
- Modal with no clear dismiss action (no X or Cancel button)
- App with gesture-only navigation and no button fallbacks
- Multiple stacked modals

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

### Buttons
- Destructive actions (delete, irreversible cancel) must be **red** and require confirmation
- Primary button must have sufficient contrast against the background
- Avoid text-only buttons without clear visual hierarchy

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

### VoiceOver
- Every interactive element must have a descriptive `accessibilityLabel`
- Informational images need an `accessibilityLabel`; decorative images must be marked `isAccessibilityElement = false`
- Reading order must follow logical sequence

### Minimum Requirements
- **Color contrast**: 4.5:1 minimum (WCAG AA)
- **Dynamic Type**: Support all sizes including Accessibility sizes
- **Reduce Motion**: Respect `UIAccessibility.isReduceMotionEnabled` — do not force animations when this setting is enabled
- **Touch targets**: 44×44pt minimum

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
