# Haptics and sound

Research pass, 26 Nov 2026. Haptics were **not in the plan at all** before this
pass — that is the finding. A game-feel app whose throw and death are silent to
the touch is a different product.

## 1. The vocabulary, and Apple's own meanings

Three pre-made generators, no custom code:

| Generator | Styles / cases | Apple's stated meaning |
|---|---|---|
| `UIImpactFeedbackGenerator` | `.light` `.medium` `.heavy` `.rigid` `.soft` | a collision between small / medium / large / inflexible / compressible objects |
| `UINotificationFeedbackGenerator` | `.success` `.warning` `.error` | the outcome of a task |
| `UISelectionFeedbackGenerator` | — | a value changing (picker, toggle) |

Rules from the HIG (`Playing haptics`), all directly binding on us:

- **Do not re-purpose a standard pattern.** If success already means success
  everywhere on iOS, it means success here.
- **One meaning per pattern, held consistently.** Their example: a failure pattern
  reused for a level completion will be confused.
- **Match intensity *and sharpness* to the animation.** Soft→soft, crisp→crisp.
- **Do not overuse.** "Often, the best haptic experience is one that people may
  not be conscious of, but miss when it's turned off."
- **Prefer short haptics on discrete events.** Long ones "dilute the meaning".
- **Make haptics optional** — and the app must be enjoyable without them.
- **Do not let haptics interfere with the camera, gyroscope or microphone.** Ours
  has a full-screen camera gate.

## 2. Custom patterns: Core Haptics

- `CHHapticEngine` — the connection to the haptic server. "Even though you can
  define a haptic pattern without an engine, you need the engine to play it."
  It is **not a singleton**; you may create several; it is thread-safe.
- `CHHapticPattern` — a collection of `CHHapticEvent`s. Two useful types:
  *transient* (a tap) and *continuous* (sustained), plus custom audio events.
- `CHHapticAdvancedPatternPlayer` — needed for loop, seek, pause, resume.
- Two handlers must be set **before** starting: `resetHandler` (after a media
  server failure — restart, re-register audio, recreate players) and
  `stoppedHandler` (audio session interrupt, app suspended, idle timeout, system
  error). Idle timeout is the one that will bite: the system stops an idle engine
  to save power, and the next haptic must restart it.
- `isAutoShutdownEnabled = false` keeps the engine alive; the cost is battery.

**AHAP** is the authoring format: a JSON-like file, `Pattern` + `Version` at the
top, events with `Time`/`Duration`/`EventType`/`EventParameters`. It is forgiving —
missing keys take defaults, out-of-range values clamp, unknown keys are ignored —
so it can be written in any text editor, diffed, and reviewed. Event parameters:
`HapticIntensity` 0–1, `HapticSharpness` 0–1, `AttackTime`/`DecayTime`/`ReleaseTime`
0–1, `Sustained` 0/1, plus `AudioVolume`/`AudioPitch`/`AudioPan`/`AudioBrightness`.
**0 and 1 are normalised bounds, not physical units.** Dynamic parameters
(`HapticIntensityControl` multiplicative; `HapticSharpnessControl` additive,
continuous-only) modulate a pattern during playback; `ParameterCurve` schedules
the change linearly over time.

One authoring bonus for a Linux-only workflow: **macOS QuickLook renders an
`.ahap` file's structure** (Space on the file in Finder) — transient events blue,
continuous orange. That is a review surface we can produce in CI, even though it
cannot tell us how anything feels.

## 3. The hard boundary

- **The simulator does not play haptics.** Apple's own session says so; a physical
  iPhone 8 or newer is required, and the phone must not be silenced with the volume
  low.
- **A recording cannot record what someone felt.** Screen recordings diagnose
  scheduling, not feel.
- So: haptics are the one part of this product that **cannot be reviewed by the
  founder from a PNG on a Linux desktop**. It has to be felt, on a phone, once.
  Everything authorable — pattern files, which generator, which style, the
  timing offsets — is authorable here.

## 4. Timing, honestly

- No source gives a millisecond figure for haptic latency relative to a frame, no
  figure for Taptic Engine taps per second, and no benchmark of `AVAudioPlayer` vs
  `AVAudioEngine`+`AVAudioPlayerNode` vs `SystemSoundID`. **All unverified.**
- What is documented is structural: the moment the app decides, the scheduled event
  time, and the moment output reaches the person are three different times. Fire
  from the same semantic event as the animation; do not predict a collision.
- `prepare()` on the UIKit generators, and building the player ahead of the
  interaction, are the documented latency defences. Starting a stopped engine
  inside `playPattern(from:)` delays playback; synchronous `start()` blocks its
  calling thread.
- `CHHapticEngine.currentTime` **does not correlate** with other media frameworks'
  clocks. Do not hand it an audio timeline's time.
- Apple positions sound and haptics as one authored unit: an AHAP can carry
  `AudioCustom` + `HapticContinuous`, and `registerAudioResource` registers a sound
  as a pattern waveform. Register once, keep the player, fire with a per-clip
  impact offset (e.g. 0.12 s into the recording).

## 5. Devices without haptics

`CHHapticEngine.capabilitiesForHardware().supportsHaptics` is **false** on iPad,
iPod touch and Vision Pro. The documented response is to substitute stronger audio
or visual feedback. Android is a separate translation later (D-7).

## 6. Sound

- Freesound licences are **per sound**: CC0 (use freely, no credit), CC-BY (credit
  required), CC-BY-NC (**not usable in a paid app**), plus legacy Sampling+ (skip).
  A free tier only, no monetisation — but treat NC as off-limits anyway, because
  D-11 could change.
- Attribution shape: "This [work] uses these sounds from freesound:" + per-sound
  lines. Remix rule: a CC-BY source may be redistributed as BY or BY-NC but never
  as CC0, and downstream users must attribute every upstream author.
- Verification procedure: open the individual sound page, not the search list.
- **Unverified:** the Sonniss GDC bundle terms (page was Cloudflare-blocked); how
  `AVAudioSession` categories interact with the physical mute switch; comparative
  audio latency figures.

## 7. OS toggles that will apply anyway

- **System Haptics** (Settings → Sounds & Haptics) — a user-level off switch.
  Whether a third-party app can *detect* it is **unverified**; capability query is
  not the same thing.
- **Reduce Motion** (Settings → Accessibility → Motion) — separate control,
  separate expectation. Nothing in the retrieved record says it should suppress
  haptics; nothing says it should not.
- **Keyboard Feedback** (Sound / Haptic / both) is a separate toggle again.

## 8. What the evidence does and does not support

One peer-reviewed measurement exists (Yoshida et al., World Haptics 2023, 20
participants, iPhone 11, 26 stimulus combinations): mean response time **528 ± 105
ms** for low visual, **320 ± 43 ms** for high audio + haptic + visual. Redundant
multimodal feedback speeds reaction. It says nothing about retention or perceived
quality — **no study of either was found, and no critique arguing haptics are
overrated was found either.** The "it feels premium" claim is practitioner opinion.

## Sources

- HIG, Playing haptics — https://developer.apple.com/design/human-interface-guidelines/playing-haptics
- `UIImpactFeedbackGenerator` + `FeedbackStyle` — https://developer.apple.com/documentation/uikit/uiimpactfeedbackgenerator
- Core Haptics — https://developer.apple.com/documentation/corehaptics
- AHAP files — https://developer.apple.com/documentation/corehaptics/representing-haptic-patterns-in-ahap-files
- Engine lifecycle — https://developer.apple.com/documentation/corehaptics/preparing-your-app-to-play-haptics
- WWDC21 "Practice audio haptic design" — https://www.youtube.com/watch?v=qcO9NMKn3Ao
- Syncing haptics with audio and animation — https://www.haptrix.com/learn/syncing-haptics-with-audio-and-animation
- Freesound licensing — https://freesound.org/help/faq
- Yoshida et al. — https://arxiv.org/abs/2305.17180
