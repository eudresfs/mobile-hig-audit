# Store Policies — App Store & Google Play (2026)

> Sources: Apple App Store Review Guidelines + Google Play Developer Policy Center
> Last verified: March 2026

---

## Table of Contents
1. [Pre-Submission Checklist — App Store (iOS)](#checklist-ios)
2. [Pre-Submission Checklist — Google Play (Android)](#checklist-android)
3. [Prohibited Content](#prohibited)
4. [User-Generated Content (UGC)](#ugc)
5. [Monetization & Payments](#monetization)
6. [Metadata & Store Listing](#metadata)
7. [Sensitive Categories](#sensitive)

---

## 1. Pre-Submission Checklist — App Store (iOS) {#checklist-ios}

### Technical
- [ ] Built with Xcode for **iOS 26 SDK** or later (required after April 28, 2026)
- [ ] Tested on a **physical device** (not only Simulator)
- [ ] Zero crashes on launch and primary flows
- [ ] Zero placeholder content (Lorem ipsum, test images, non-functional buttons)
- [ ] `PrivacyInfo.xcprivacy` (Privacy Manifest) included if app uses data-accessing APIs
- [ ] All `NSUsageDescription` strings filled in Info.plist for every requested permission
- [ ] Demo credentials provided in App Review Notes (if app has login)
- [ ] App functions offline or shows appropriate error state without network
- [ ] Backend services are live and accessible (not staging/down) during review period
- [ ] Account deletion flow available inside the app (if account creation exists)

### Design
- [ ] Dark Mode supported OR Light Mode explicitly forced via Info.plist
- [ ] Dynamic Type supported — layout reflows at all accessibility sizes
- [ ] Touch targets ≥ 44×44pt
- [ ] Safe Area respected on all edges (no content behind notch or home indicator)
- [ ] Swipe-to-back (left-edge) gesture not blocked
- [ ] Supported orientations declared correctly in Info.plist

### Privacy
- [ ] Privacy Nutrition Labels filled correctly in App Store Connect
- [ ] Privacy Nutrition Labels **consistent** with actual app and SDK behavior
- [ ] Privacy Policy URL in App Store listing
- [ ] Privacy Policy URL accessible inside the app
- [ ] Privacy Policy URL returns HTTP 200 (not broken)

### Age Rating (2026 — New System)
- [ ] Age rating questionnaire completed with the new system (4+, 9+, 13+, 16+, 18+)
- [ ] AI assistants / chatbot features factored into the age rating
- [ ] Creator apps: age restriction mechanism implemented for content exceeding age rating

### Monetization
- [ ] All digital paid content uses StoreKit IAP
- [ ] "Restore Purchases" button present and functional (if applicable)
- [ ] Subscription terms clearly shown: price, duration, auto-renewal, cancellation
- [ ] No external purchase links for digital content (outside US storefront — see IAP section)

### Metadata
- [ ] Screenshots reflect the **current** version of the app
- [ ] Description does not contain keyword stuffing
- [ ] Correct category selected
- [ ] App icon does not imitate or use another developer's brand/icon (Guideline 4.1c — 2025 update)
- [ ] Support URL works and contact information is valid
- [ ] App Name does not contain third-party brand names without permission

---

## 2. Pre-Submission Checklist — Google Play (Android) {#checklist-android}

### Technical
- [ ] Target API Level ≥ 35 (Android 15) for new apps and updates
- [ ] Google Play Billing Library **7.0.0+** (if using in-app purchases)
- [ ] Build format is `.aab` (Android App Bundle)
- [ ] 64-bit binaries included (if app contains native code)
- [ ] 16KB page size alignment (native code apps)
- [ ] Tested on a physical device
- [ ] Zero crashes on launch and primary flows
- [ ] Zero ANRs (Application Not Responding)
- [ ] Zero placeholder content
- [ ] Demo credentials provided in submission form (if app has login)
- [ ] Edge-to-edge layout implemented (Android 15+) — `WindowInsets` handled correctly
- [ ] Back gesture works correctly on all screens (uses `OnBackPressedDispatcher`, not deprecated `onBackPressed`)

### Privacy
- [ ] Data Safety Form filled correctly in Google Play Console
- [ ] Data Safety Form **consistent** with actual app and all SDK behaviors
- [ ] Privacy Policy URL in Play Store listing
- [ ] Privacy Policy accessible inside the app
- [ ] Runtime permissions requested in context of use, not on launch
- [ ] Photo Picker API used instead of broad storage permissions (Android 13+)
- [ ] SDK privacy declarations verified (analytics, ads SDKs)

### Closed Testing (Personal accounts — New Developers)
- [ ] 12 real testers opted in for 14 consecutive days before applying for production access
  *(This requirement applies to new personal developer accounts, not organizations)*

### Monetization
- [ ] All digital paid content uses Google Play Billing
- [ ] Subscription terms clearly shown: price, period, auto-renewal, cancellation
- [ ] Subscription management link accessible inside the app
- [ ] No external purchase links for digital content

### Metadata
- [ ] Title ≤ 30 characters
- [ ] Short description ≤ 80 characters
- [ ] Screenshots focus on the UI, not just text banners
- [ ] Content Rating Questionnaire answered honestly
- [ ] App icon does not imitate well-known apps or brands
- [ ] App Name does not contain third-party brand names without permission

---

## 3. Prohibited Content {#prohibited}

### Absolute Prohibition (Rejection + Account Ban)
- Sexual content involving minors (CSAM) — zero tolerance
- Malware, spyware, stalkerware
- Apps that facilitate violence, terrorism, or illegal activities
- Apps that collect data without consent for third-party tracking without disclosure

### Restricted (Require Specific Category + Justification)
- Adult/sexual content: allowed in specific categories with age gates
- Gambling/betting: requires license; not available in all countries
- Alcohol and tobacco: mandatory age gate
- Weapons: only legal accessories; no illegal modifications
- Violent content: acceptable threshold depends on content rating

### Everyday Violations (Common Rejection Causes)
- Medical information without disclaimers
- Cure/diagnosis claims without scientific backing
- Content trivializing self-harm, suicide, or eating disorders
- False news presented as factual
- Defamatory content about identifiable real people

---

## 4. User-Generated Content (UGC) {#ugc}

If the app allows users to post content (text, images, video, comments):

### Required — Both Platforms
- [ ] "Report" button on every content item
- [ ] "Block user" button on every user profile
- [ ] Content moderation mechanism (can be manual initially)
- [ ] In-app support contact accessible
- [ ] Account and data deletion mechanism (GDPR/LGPD)

### App Store — Additional
- [ ] Age gate for apps with UGC that may be inappropriate for minors
- [ ] Active moderation demonstrable (Apple may test by posting content)
- [ ] **Creator apps (2026)**: Age restriction mechanism required for content that exceeds the app's age rating — verified or declared age must gate access

### Google Play — CSAE Policy (Effective Jan 2026) {#csae}
- [ ] Child Sexual Abuse and Exploitation (CSAE) policy visible in the app
- [ ] In-app mechanism to report CSAE content
- [ ] Compliance declaration in Play Console
- [ ] This applies to **any app** that allows users to share content with other users

---

## 5. Monetization & Payments {#monetization}

### Summary Table
| Purchase type | App Store | Google Play |
|---|---|---|
| Digital content (features, coins, subscriptions) | StoreKit IAP required | Play Billing required |
| Physical goods | Any payment | Any payment |
| Services outside app (Uber, food delivery) | Any payment | Any payment |
| User-to-user marketplace (physical) | Any payment | Any payment |
| NFTs (digital content) | StoreKit IAP | Subject to review |

### Subscriptions — Mandatory Disclosures
- Show price and duration BEFORE confirmation
- Clearly state auto-renewal
- Trial periods must be clearly communicated
- Cancellation must be easy to find
- App Store: Apple shows terms automatically in the IAP dialog
- Google Play: Show terms before triggering the Play Billing flow

### Loan Apps — 2025/2026 Update
- Max APR: **36%** including costs and fees (both platforms)
- Cannot require repayment in full in 60 days or less (both platforms)
- Short-term loan exceptions: only Pakistan (Google Play, specific conditions)

---

## 6. Metadata & Store Listing {#metadata}

### Common Metadata Rejection Causes

**App Store:**
- Screenshots showing an old version of the app
- Keyword stuffing in description
- App Name using competitor or brand names without permission
- Description promising features the app doesn't have
- Icon that imitates well-known apps (e.g., visually similar to Instagram, TikTok)
- **2025 guideline update**: App icon/name cannot use another developer's brand without approval (4.1c)

**Google Play:**
- Title > 30 characters
- Screenshot with > ~30% text overlay
- Keyword stuffing in description
- Icon that imitates competitor apps

### App Icon Rules (Both Platforms)
- Must be unique and clearly represent the app
- Do not use icons of well-known brands (Apple, Google, etc.) without permission
- Resolution: 1024×1024px (App Store), 512×512px (Google Play)

---

## 7. Sensitive Categories {#sensitive}

### Children (< 13 years old)

**App Store Kids Category:**
- No third-party advertising
- No third-party analytics that collect data
- No links outside the app without parental approval (Ask to Buy)
- No IAP without parental approval

**Google Play Families:**
- Ads must comply with Families Ads Policy
- No targeted ads based on personal data of children
- Third-party SDKs must be on the approved Families SDK list

**Both platforms:**
- COPPA compliance (US)
- LGPD minors compliance (Brazil): legal guardian consent required
- Children-specific Privacy Policy

### Health / Medical
- Mandatory disclaimer: "does not replace professional medical advice"
- No diagnosis, cure, or treatment claims without regulatory approval
- Dosage calculators: cite source (hospital, manufacturer, regulatory body)
- Apps with health data: HealthKit (iOS) / Health Connect (Android) require specific Privacy Policy
- Do not claim device sensors perform unverified medical functions (e.g., "measures blood pressure via camera")

### Finance
- Clearly state the type of service (not a bank if it isn't)
- Investment risk disclaimers required
- No guaranteed return promises
- Maximum APR 36% for loan apps (both platforms)
- Comply with local financial regulations

### GovTech / Government
- Public data: clear usage license
- **Accessibility: WCAG 2.1 AA minimum required** for public service apps
- Robust Privacy Policy for citizen data

### AI Generative Content {#ai-gen}

**App Store (2026):**
- Mandatory disclosure: users must know they are interacting with AI
- Content reporting mechanism for AI-generated inappropriate content
- Age gate for models that may generate adult content
- AI chatbot features must be factored into the age rating questionnaire
- Do not use AI to generate content that would violate policies if created manually

**Google Play (2026):**
- Disclosure of external AI usage (OpenAI, Anthropic, Google AI, etc.)
- User consent for data use in AI models
- In-app mechanism to report AI-generated content
- Generative image AI: no non-consensual deepfake generation

**Both platforms:**
- Do not use AI to impersonate real people in a deceptive manner
- No CSAM generation under any circumstance
- Transparency about AI capabilities and limitations
