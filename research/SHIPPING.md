# Submission gates

Research pass, 26 Nov 2026. The things that reject an upload or a review, that a
design document normally never mentions.

## 1. Privacy manifest — blocking, mechanical

`PrivacyInfo.xcprivacy` at the **root of the app bundle**. Four root keys:
`NSPrivacyTracking` (false for us), `NSPrivacyTrackingDomains` (empty then),
`NSPrivacyCollectedDataTypes`, `NSPrivacyAccessedAPITypes`.

The five "required reason" categories (reason codes below come from two third-party
trackers, both of which say to re-check Apple's list before filing):

| Category | Triggers | Our likely code |
|---|---|---|
| `...CategoryUserDefaults` | `UserDefaults` / `NSUserDefaults` | `CA92.1` (app-private data). `1C8F.1` only if shared via an app group |
| `...CategorySystemBootTime` | `systemUptime`, `mach_absolute_time()` | `35F9.1` (elapsed time between in-app events) — only if we defend against clock tampering |
| `...CategoryFileTimestamp` | `stat`, `fstat`, `getattrlist`, `NSFileModificationDate`, `.contentModificationDateKey` | `C617.1` if we read timestamps inside our own container |
| `...CategoryDiskSpace` | `statfs`, `NSFileSystemFreeSize`, `volumeAvailableCapacityKey` | `E174.1` only if we pre-check space |
| `...CategoryActiveKeyboards` | `UITextInputMode.activeInputModes` | not us |

Enforcement: since **1 May 2024** App Store Connect rejects apps that do not
describe required-reason API use. Invalid manifests are rejected at upload with an
email naming the file path. Removing a manifest from an archive breaks its
signature. Apple has stated the requirement will expand to the **entire app
binary**, so first-party code counts even with zero third-party SDKs.

**Unverified:** whether SwiftData / Core Data / `NSFileCoordinator` writes trigger
the file-timestamp category. The trigger appears to be the *API call*, not the
persistence framework.

## 2. App privacy label

Apple's definition of "collect": data *transmitted off the device* in a way that
allows the developer to access it beyond servicing the request. On-device-only data
is not collected.

CloudKit private-database data **leaves the device and is retained**, and it is
tied to the user's Apple ID. That reads as collection. Counterweight: Apple also
says that when Apple frameworks or services (naming MapKit, CloudKit, App
Analytics) are used, the developer should indicate what data they collect and is
not responsible for disclosing data collected by Apple.

**Genuinely ambiguous. Resolve before submission, do not guess.** If disclosed, the
data type is "Other User Content" and/or "User ID", purpose "App Functionality",
not linked (no account of ours), not used for tracking.

## 3. Mandatory even when we collect nothing

- **Privacy policy URL** — required metadata field for iOS. And 5.1.1(i) also
  requires a link **inside the app**. The policy must say what is collected "if
  any", all uses, third-party sharing, retention and deletion, and how to revoke.
- **Age rating** — the questionnaire must be completed or the app cannot be
  published. From **16 Nov 2026** there are new content descriptors for *Shared
  Location* and *Dating and Relationships*; declarations are mandatory for all apps
  by **12 Jan 2027**. Ours are two negatives, but dated.
- **Screenshots** — at least one, up to 10 per size. Minimum for iPhone with Dynamic
  Island (medium): **1179 × 2556** or 1206 × 2622. No alpha channel. Must show the
  app in use, not title art or a splash screen.
- **App icon** — 1024 × 1024 with `Single Size`, and iOS now also takes **dark** and
  **tinted** variants (tinted is supplied as a grayscale image; dark with a
  transparent background). A near-black app needs a designed tinted icon.

## 4. Traps with dates on them

- **`ITMS-90870` — missing launch screen.** Apps built with the **iOS 27 SDK** must
  have `UILaunchStoryboardName`, `UILaunchStoryboards`, `UILaunchScreen` or
  `UILaunchScreens` in `Info.plist`. New SwiftUI projects get `UILaunchScreen` by
  default when "Generate Info.plist File" and "Launch Screen (Generation)" are on.
  We are on an iOS 26 floor (D-21); this arms itself when CI's Xcode moves.
- **Export compliance.** Set `ITSAppUsesNonExemptEncryption = NO` to stop the
  per-build questionnaire. The rule actually documented is that OS-provided
  encryption such as HTTPS is typically exempt from *documentation upload*, and
  proprietary encryption is not. **CloudKit-specific exemption is an inference,
  not a documented statement.** France has its own control regime (ANSSI).
- **Xcode 26 required since 28 Apr 2026** (already in `SYSTEMS.md`).
- **TestFlight** — builds expire after **90 days**; up to 10,000 external and 100
  internal testers; the **first build added to a group is reviewed**; TestFlight
  builds talk to **Production** CloudKit, which is why §5.4 of `PLANNING.md` is the
  only honest sync test.

## 5. Review guidelines that actually apply here

| Section | Bearing on us |
|---|---|
| **2.1 Completeness** | Final version, no placeholder text, tested on device, no crashes. A hang on a missing iCloud account is a 2.1 failure |
| **2.3.1(a)** | Every feature must be described with specificity in Notes for Review — including the iCloud behaviour |
| **2.5.1** | Public APIs only; run on the current shipping OS; use frameworks for their intended purpose |
| **4.2 Minimum functionality** | Must be more than a repackaged web page; must have lasting value or utility |
| **5.1.1(i)** | Privacy policy link in metadata **and** in-app |
| **5.1.1(ii)–(iv)** | Consent, data minimisation, and — relevant to the **camera gate** — use the out-of-process picker or share sheet rather than requesting full library access where possible |
| **5.1.2** | No requiring system functionality to access features. Relevant to anything gated on iCloud |
| **4.5.4** | Push notifications must not be required for the app to function — moot, we have none (D-13) |
| **3.1.1** | If we ever unlock anything, it must be in-app purchase. Points are a score (D-36), so we are clear |

## 6. Legal, founder-owned

- **EU DSA trader status.** Must be declared in App Store Connect even if we do not
  distribute in the EU. Trader = acting for purposes relating to trade, business,
  craft or profession. Factors: revenue from the app, commercial promotion, VAT
  registration, and whether it was developed in a professional capacity. **A
  hobbyist who never intends to commercialise may not be a trader** — but this is
  explicitly the developer's own assessment, not Apple's. Not legal advice.
- **A free app needs no Paid Apps Agreement**, no banking and no tax details. The
  Apple Developer Program License Agreement governs distribution. There is no
  "no IAP" declaration anywhere.
- **Name clearance** — still open (`PLANNING.md` §6).

## 7. iCloud absent

`CKAccountStatus.noAccount` is documented in one line: "the device doesn't have an
iCloud account." **No Apple source says a local-only fallback is mandatory, and no
source says review rejects an app that is unusable without iCloud.** What is
documented: 2.1 rejects crashes and instability, and 5.1.1(v) says an app without
significant account-based features should work without a login. The defensible
position: handle `.noAccount` explicitly, degrade to local persistence, and
describe it in Notes for Review.

Known lever: `ModelConfiguration.CloudKitDatabase` has `.automatic`, `.private(id)`
and `.none`. `.none` disables managed CloudKit sync. CloudKit's production schema is
**additive only** and must be **deployed manually** in the CloudKit Dashboard;
`initializeCloudKitSchema` drops to the Core Data layer and should be `#if DEBUG`
only (`SYSTEMS.md`).

## Sources

- Privacy manifest files — https://developer.apple.com/documentation/bundleresources/privacy-manifest-files
- Required reason API — https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api
- TN3183 (authoring entries) — https://developer.apple.com/documentation/technotes/tn3183-adding-required-reason-api-entries-to-your-privacy-manifest
- Reason-code reference, third party — https://orbitkit.io/blog/required-reason-api-complete-reference
- App privacy details — https://developer.apple.com/app-store/app-privacy-details
- Manage App Privacy — https://developer.apple.com/help/app-store-connect/manage-app-information/manage-app-privacy
- App Review Guidelines (updated 16 Oct 2026) — https://developer.apple.com/app-store/review/guidelines
- Age ratings — https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions
- Age rating news, 2 Nov 2026 — https://developer.apple.com/news?id=yxkh08us
- Screenshot specifications — https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- App preview specifications — https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications
- Configuring your app icon — https://developer.apple.com/documentation/xcode/configuring-your-app-icon
- TN3208 launch screen / `ITMS-90870` — https://developer.apple.com/documentation/technotes/tn3208-preparing-your-apps-launch-screen-to-meet-app-store-requirements
- Export compliance — https://developer.apple.com/documentation/security/complying-with-encryption-export-regulations
- `ITSAppUsesNonExemptEncryption` — https://developer.apple.com/documentation/bundleresources/information-property-list/itsappusesnonexemptencryption
- DSA trader requirements — https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements
- TestFlight overview — https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview
- Agreements — https://developer.apple.com/help/app-store-connect/manage-agreements/sign-and-update-agreements
- `CKAccountStatus.noAccount` — https://developer.apple.com/documentation/cloudkit/ckaccountstatus/noaccount
