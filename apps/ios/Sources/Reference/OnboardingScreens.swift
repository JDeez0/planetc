import SwiftUI

/// Onboarding, as the founder described it (DESCRIPTION.md Part 1), rendered on the System
/// composition with the tab bar hidden (D-101).
///
/// Every word in this file is the founder's, verbatim — including `Lets` without an apostrophe
/// and the stray `j` — because `DESCRIPTION.md` is source and the copy belongs to them (D-39,
/// D-107). Nothing here is animated: each case is one beat's **arrived** state, which is what a
/// still render can honestly show (D-113, Tier A).
///
/// The beats are `S0`…`S9` in the description; the ones written `S3b` and `S5b` are states the
/// description puts inside a single screen and that a founder judges separately.
enum OnboardingBeat: String, CaseIterable, Sendable {
    case launch        // S0 — the wordmark
    case premise       // S1 — the three lines
    case star          // S2 — five colourways
    case dubFirst      // S3 — first swipe up
    case dubSecond     // S3 — second line appears, the diamond has risen
    case dubThrown     // S3 — the counter says 1
    case plans         // S4 — `new plan`
    case sheet         // S5 — the form, opened by demonstration
    case sheetSkipped  // S5b — blurred, `skip em for now`
    case planetBorn    // S6 — the blue region becomes a planet
    case arc           // S7 — the `me` / `Test` arc under the hold, on the System
    case arcWide       // S7b — the same arc from further away: a bigger radius, lit from inside
    case arcScored     // S7c — the same again, with a drop on the planet, the score at 2, a plain blue arc
    case close         // S8 — `good luck.`
    case open          // S9 — the bar appears
}

struct OnboardingScreen: View {
    var beat: OnboardingBeat
    var canvas: CGSize = CGSize(width: Layout.width, height: Layout.height)
    /// The colourway picked in S2; the default blue until the founder says otherwise.
    private let chosen = Tokens.Palette.planet1

    var body: some View {
        ZStack {
            Tokens.Palette.base
            scene
            content
        }
        .frame(width: canvas.width, height: canvas.height)
        .clipped()
    }

    // MARK: - what is behind the copy

    @ViewBuilder
    private var scene: some View {
        switch beat {
        case .launch, .premise:
            EmptyView()

        case .star:
            StarField(size: canvas).opacity(0.5)

        case .dubFirst, .dubSecond, .dubThrown, .plans:
            // "Very faint stars fade into the background" (S3). The sun is the user's own icon
            // (D-119), and every state of S3 holds it in one place (`sunElement`); S4 keeps
            // `sun.alone`. Neither is in the upper third it takes once the orbits are around it.
            StarField(size: canvas).opacity(0.55)
            sunAvatar
            if beat == .dubThrown || beat == .plans {
                ScoreCounter(canvasWidth: canvas.width)
            }
            if beat == .dubThrown {
                // The same drop, on the sun, in dark blue: the sun is the user's own icon, so the thing
                // that has just landed on it is theirs (founder, 6 Dec; D-219).
                sunDrop
            }

        case .sheet, .sheetSkipped:
            StarField(size: canvas).opacity(0.4)
            sheet

        case .planetBorn:
            // S6: the same sky and the same sun as everywhere else, with a planet arriving **orbiting**
            // it — `planet.born` across, on an orbit of `planet.orbit.radius` at `planet.orbit.angle`,
            // so it sits near the sun and never on top of it (founder, 6 Dec; D-169). Its colour is the
            // swatch S5b has selected, so the thing that was just made is visibly the thing that was
            // chosen — a red plan, a red planet (D-203).
            StarField(size: canvas).opacity(0.5)
            bornOrbit
            sunAvatar
            // The style is the System's, not S6's own: the same `PlanetBody` gradient every planet in
            // the System wears — light from the upper left, falling to 55 % at the limb — so a planet
            // being born looks like a planet, not like a disc of the sheet's blue (founder, 6 Dec; D-200).
            // Size is unchanged: the gradient shades the disc, it does not resize it.
            if beat == .arcScored {
                // The planet is **going**, so it is drawn as the cartoon of going: straight rays pointing
                // at where its middle was (founder, 6 Dec; D-230).
                vanishBurst
                    .position(orbitingPlanetCentre)
            } else {
                PlanetBody(
                    radius: Tokens.Planet.born / 2,
                    colour: planColour,
                    isSpent: false
                )
                .position(orbitingPlanetCentre)
            }
            if beat == .arcScored {
                // A single maroon raindrop on the planet's own edge, a quarter of its diameter long — the
                // one deep colour on the screen, sitting *on* the body rather than being part of it
                // (founder, 6 Dec; D-217).
                let length = Tokens.Planet.born * Tokens.Drop.share
                let radius = Tokens.Planet.born / 2 * Tokens.Drop.inset
                let angle = Tokens.Drop.angle * .pi / 180
                Raindrop()
                    .fill(Tokens.Palette.drop)
                    .frame(width: length * Tokens.Drop.aspect, height: length)
                    .rotationEffect(.degrees(Tokens.Drop.turn))
                    .position(
                        // its centre sits just **inside** the rim, at the planet's top right
                        x: orbitingPlanetCentre.x + radius * cos(angle),
                        y: orbitingPlanetCentre.y - radius * sin(angle)
                    )
            }
            // Every screen that shows the System shows the score, in the one style the app has for it
            // (founder, 6 Dec; D-201, D-204).
            ScoreCounter(canvasWidth: canvas.width)

        case .arc, .arcWide, .arcScored:
            // S7 is **S6 with two things added** — the arc and the dub (founder, 6 Dec; D-205). The same
            // sky, the same sun with its face and its light, the same red planet on the same oval, the
            // same score. Nothing here is a second composition of the System: the screen continues the
            // one before it, and only the arc and the thing in the hand are new.
            StarField(size: canvas).opacity(0.5)
            bornOrbit
            sunAvatar
            if beat == .arcScored {
                // The planet is **going**, so it is drawn as the cartoon of going: straight rays pointing
                // at where its middle was (founder, 6 Dec; D-230).
                vanishBurst
                    .position(orbitingPlanetCentre)
            } else {
                PlanetBody(
                    radius: Tokens.Planet.born / 2,
                    colour: planColour,
                    isSpent: false
                )
                .position(orbitingPlanetCentre)
            }
            if beat == .arcScored {
                // A single maroon raindrop on the planet's own edge, a quarter of its diameter long — the
                // one deep colour on the screen, sitting *on* the body rather than being part of it
                // (founder, 6 Dec; D-217).
                let length = Tokens.Planet.born * Tokens.Drop.share
                let radius = Tokens.Planet.born / 2 * Tokens.Drop.inset
                let angle = Tokens.Drop.angle * .pi / 180
                Raindrop()
                    .fill(Tokens.Palette.drop)
                    .frame(width: length * Tokens.Drop.aspect, height: length)
                    .rotationEffect(.degrees(Tokens.Drop.turn))
                    .position(
                        // its centre sits just **inside** the rim, at the planet's top right
                        x: orbitingPlanetCentre.x + radius * cos(angle),
                        y: orbitingPlanetCentre.y - radius * sin(angle)
                    )
            }
            if beat == .arcScored {
                // the vanish's language again, quieter and shorter, around the digit only — a hint that
                // the score just moved rather than a second event (founder, 6 Dec; D-235)
                scoreBurst
            }
            ScoreCounter(value: beat == .arcScored ? "2" : "1", canvasWidth: canvas.width)
            // S7c has no arc: the throw is over and the arc has gone (D-218).
            if beat != .arcScored {
                arcPicker
            }

        case .close:
            SystemScreen(variant: .six, canvas: canvas, showsChrome: false, sunColour: chosen)
                .blur(radius: 14)

        case .open:
            SystemScreen(variant: .six, canvas: canvas, showsChrome: true, sunColour: chosen)
        }
    }

    /// S2's five colourways with the chosen one ringed. Placed by the case, not stacked.
    private var colourways: some View {
        HStack(spacing: 18) {
            ForEach(Array(Tokens.Palette.planets.enumerated()), id: \.offset) { entry in
                Avatar(colour: entry.element, diameter: Tokens.Chrome.avatarDiameter)
                    .overlay(
                        Circle()
                            .strokeBorder(
                                entry.offset == 0 ? Tokens.Palette.text.opacity(0.9) : .clear,
                                lineWidth: 2
                            )
                            .frame(
                                width: Tokens.Chrome.avatarDiameter + 12,
                                height: Tokens.Chrome.avatarDiameter + 12
                            )
                    )
            }
        }
    }

    /// The sun, wherever a screen shows it: one size, one row of the manifest.
    /// The sun, as every screen draws it: the user's icon (D-119), its face intact, and — because it
    /// stands in the middle of a System — the same light `SunBody` gives off (founder, 6 Dec; D-201).
    /// The glow is behind the face, so the arcs are never washed out by it.
    private var sunAvatar: some View {
        let diameter = Tokens.Chrome.avatarDiameter * 1.35
        return ZStack {
            SunGlow(colour: chosen, diameter: diameter)
            Avatar(colour: chosen, diameter: diameter)
        }
        .position(
            CGPoint(
                x: Layout.sun.point(size: CGSize(width: diameter, height: diameter)).x,
                // the same lift S6's orbit takes, from the same value, so the sun and its oval cannot
                // part company on S7
                y: Layout.sun.point(size: CGSize(width: diameter, height: diameter)).y - systemLift
            )
        )
    }

    /// The small burst around S7c's score digit: four short rays, a hairline, at `score.opacity`. Its
    /// radius is chosen so it stops clear of the `W` badge to the digit's left (D-235).
    private var scoreBurst: some View {
        // the digit's own optical centre, taken from the manifest's anchor rather than re-derived
        let size = CGSize(
            width: Tokens.TypeScale.statement.size * 0.6,
            height: Tokens.TypeScale.statement.size
        )
        let centre = Layout.count.point(size: size)
        return ZStack {
            ForEach(0..<Int(Tokens.Score.rays), id: \.self) { ray in
                Capsule()
                    .fill(Tokens.Palette.textMuted.opacity(Tokens.Score.opacity))
                    .frame(width: Tokens.Score.width, height: Tokens.Score.length)
                    .offset(y: -(Tokens.Score.inner + Tokens.Score.length / 2))
                    .rotationEffect(.degrees(360 / Tokens.Score.rays * CGFloat(ray)))
            }
        }
        .frame(width: 40, height: 40)
        .position(centre)
    }

    /// The vanish: **straight rays pointing at the middle** in the planet's own orange — the Walmart-spark
    /// arrangement — with **two small arcs kept at the middle** inside them (founder, 6 Dec; D-230, D-231).
    /// The rays say *gone*; the rings at the centre are the mark of where the body was.
    private var vanishBurst: some View {
        let radius = Tokens.Planet.born / 2
        let inner = radius * Tokens.Vanish.inner
        let length = radius * Tokens.Vanish.length
        return ZStack {
            // the **middle keeps its rings**: two small arcs, turned off each other, inside the rays
            ForEach(0..<Int(Tokens.Vanish.rings), id: \.self) { ring in
                let ringRadius = radius * (Tokens.Vanish.ringInner + Tokens.Vanish.ringStep * CGFloat(ring))
                Circle()
                    .trim(from: 0, to: Tokens.Vanish.ringArc)
                    .stroke(
                        planColour,
                        style: StrokeStyle(lineWidth: Tokens.Vanish.width, lineCap: .round)
                    )
                    .rotationEffect(.degrees(Tokens.Vanish.ringTurn * CGFloat(ring)))
                    .frame(width: ringRadius * 2, height: ringRadius * 2)
            }
            // and the rays outside them
            ForEach(0..<Int(Tokens.Vanish.rays), id: \.self) { ray in
                Capsule()
                    .fill(planColour)
                    .frame(width: Tokens.Vanish.width, height: length)
                    .offset(y: -(inner + length / 2))
                    .rotationEffect(
                        .degrees(Tokens.Vanish.turn + 360 / Tokens.Vanish.rays * CGFloat(ray))
                    )
            }
        }
        .frame(width: radius * 2, height: radius * 2)
    }

    /// The drop on the sun, on S3c. Same angle, same inset and the same share of the body's diameter as
    /// the planet's — only the body and the colour are different (D-219).
    private var sunDrop: some View {
        let diameter = Tokens.Chrome.avatarDiameter * 1.35
        // measured against the **planet's** diameter, not the sun's: the same mark, small on a big body
        let length = Tokens.Planet.born * Tokens.Drop.share * Tokens.Drop.sunScale
        let radius = diameter / 2 * Tokens.Drop.inset
        let angle = Tokens.Drop.angle * .pi / 180
        let centre = Layout.sun.point(size: CGSize(width: diameter, height: diameter))
        return Raindrop()
            .fill(Tokens.Palette.dropSun)
            .frame(width: length * Tokens.Drop.aspect, height: length)
            .rotationEffect(.degrees(Tokens.Drop.turn))
            .position(x: centre.x + radius * cos(angle), y: centre.y - radius * sin(angle))
    }

    /// Where S6's planet sits: on the sun's orbit, `planet.orbit.radius` out at `planet.orbit.angle`
    /// above the horizontal. One place for one orbit, so the sun and the planet cannot drift apart.
    /// The orbit the born planet rides, drawn exactly as the System draws its own (`OrbitRing`): an
    /// **oval at `orbit.aspect`, tilted `orbit.tilt`**, a hairline in `textFaint` at 0.16.
    ///
    /// It is an oval, and the planet's own centre is the same oval, because a ring the planet does not
    /// sit on is a drawing of an orbit rather than an orbit (D-200, corrected by D-201). The first
    /// reading of this drew a circle — the path the polar formula produced — which was honest but made
    /// the one orbit on the screen the only circular one in the app.
    private var bornOrbit: some View {
        Ellipse()
            .strokeBorder(Tokens.Palette.textFaint.opacity(0.16), lineWidth: 1)
            .frame(
                width: Tokens.Planet.orbitRadius * 2,
                height: Tokens.Planet.orbitRadius * 2 * Tokens.Orbit.aspect
            )
            .rotationEffect(.degrees(Double(Tokens.Orbit.tilt)))
            .position(bornOrbitCentre)
    }

    /// How far S7 lifts S6's whole system element — the sun, the oval and the planet **together**, so
    /// the arc and the dub have room beneath them and nothing about the pair's own composition changes
    /// (founder, 6 Dec; D-206). S6 has no lift: its planet is arriving, and the sky is otherwise empty.
    private var systemLift: CGFloat { beat == .arc || beat == .arcWide ? Tokens.Chrome.systemLift : 0 }

    /// The sun's centre — where every orbit in the System is centred, S6's included.
    private var bornOrbitCentre: CGPoint {
        let point = Layout.sun.point(
            size: CGSize(
                width: Tokens.Chrome.avatarDiameter * 1.35,
                height: Tokens.Chrome.avatarDiameter * 1.35
            )
        )
        // `.point` counts up the page, and SwiftUI counts down, so a lift is a subtraction here
        return CGPoint(x: point.x, y: point.y - systemLift)
    }

    /// The born planet's centre: the polar point `planet.orbit.angle` along the oval, rotated by the
    /// oval's own `orbit.tilt` — the same two steps `PlanetField.placements` takes for every planet in
    /// the System, so the planet and its ring can never disagree.
    private var orbitingPlanetCentre: CGPoint {
        let sun = bornOrbitCentre
        let radians = Tokens.Planet.orbitAngle * .pi / 180
        let onOval = CGPoint(
            x: Tokens.Planet.orbitRadius * cos(radians),
            y: -Tokens.Planet.orbitRadius * Tokens.Orbit.aspect * sin(radians)
        )
        let tilted = PlanetField.rotate(onOval, byDegrees: Tokens.Orbit.tilt)
        return CGPoint(x: sun.x + tilted.x, y: sun.y + tilted.y)
    }

    // MARK: - the copy

    @ViewBuilder
    private var content: some View {
        switch beat {
        case .launch:
            // "planetc." — the founder's period — centred on the screen's middle, on the line
            // `design/layout.json` calls `wordmark` (D-126).
            ZStack(alignment: .topLeading) {
                OnGrid(
                    text: Copy.c001,
                    step: Tokens.TypeScale.wordmark,
                    weight: Tokens.TypeScale.Weight.semibold,
                    element: Layout.wordmark,
                    canvasWidth: canvas.width
                )
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .premise:
            // S1: three phrases on `left.line1…3`, `continue` on `continue` — all named in
            // `design/layout.json`, none of them numbered here.
            ZStack(alignment: .topLeading) {
                OnGrid(text: Copy.c002, element: Layout.left_line1, canvasWidth: canvas.width)
                OnGrid(
                    text: Copy.c003,
                    element: Layout.left_line2,
                    canvasWidth: canvas.width
                )
                OnGrid(text: Copy.c004, element: Layout.left_line3, canvasWidth: canvas.width)
                Placed(
                    element: Layout.continueButton,
                    baseline: Tokens.TypeScale.buttonLabel.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in continueAffordance.multilineTextAlignment(alignment) }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .star:
            // S2: the first two lines are S1's, on the same rows; the third is S2's own
            // (`s2.line3`, 20 pt above S1's third line) and the swatches follow it on
            // `left.swatches`. Placed, not stacked, so nothing above moves.
            ZStack(alignment: .topLeading) {
                OnGrid(text: Copy.c006, element: Layout.left_line1, canvasWidth: canvas.width)
                OnGrid(text: Copy.c007, element: Layout.left_line2, canvasWidth: canvas.width)
                OnGrid(text: Copy.c008, element: Layout.s2_line3, canvasWidth: canvas.width)
                colourways
                    .offset(
                        x: Layout.left_swatches.box(width: canvas.width).x,
                        y: Layout.left_swatches.top(inside: 0)
                    )
                Placed(
                    element: Layout.continueButton,
                    baseline: Tokens.TypeScale.buttonLabel.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in continueAffordance.multilineTextAlignment(alignment) }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .dubFirst, .dubSecond:
            // Above the sun: `s3.line1`, centred on the screen's middle. S3b used to add a second
            // line here; the founder removed it on 6 Dec, so the two states differ only by the dub.
            ZStack(alignment: .topLeading) {
                Placed(
                    element: Layout.s3_line1,
                    baseline: Tokens.TypeScale.statement.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in
                    Text(Copy.c009)
                        .typeStyle(Tokens.TypeScale.statement)
                        .multilineTextAlignment(alignment)
                        .fixedSize(horizontal: false, vertical: true)
                }

                // The dub itself: horizontal middle, low on the bottom, still below the sun it is
                // aimed at. S3 does not show it — it arrives with the second swipe (6 Dec) — and
                // on S3b it sits 0.14 of the height higher than it will rest.
                if beat == .dubSecond {
                    Diamond()
                        .offset(y: -canvas.height * 0.14)
                        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .bottom)
                        .padding(.bottom, Tokens.Chrome.topAir)
                }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .dubThrown:
            // The counter says 1. `continue` sits where it sits on S1 and S2 — one row, `continueButton`.
            ZStack(alignment: .topLeading) {
                Placed(
                    element: Layout.continueButton,
                    baseline: Tokens.TypeScale.buttonLabel.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in continueAffordance.multilineTextAlignment(alignment) }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .plans:
            // S4 is one sentence, centred on the screen's middle with its baseline seven cells up
            // (`plans.line1`). The `new plan` pill and the dub were removed by the founder on
            // 6 Dec (D-139); the words are the register's, C-011.
            ZStack(alignment: .topLeading) {
                Placed(
                    element: Layout.plans_line1,
                    baseline: Tokens.TypeScale.statement.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in
                    Text(Copy.attributed(Copy.c011))
                        .typeStyle(Tokens.TypeScale.statement)
                        .multilineTextAlignment(alignment)
                        .fixedSize(horizontal: false, vertical: true)
                }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .sheet, .sheetSkipped:
            VStack(alignment: .leading, spacing: 0) {
                // `Copy.attributed` is what renders `*emphasis*` and `_underline_`; a plain Text
                // shows the asterisks themselves, which the render caught (D-191).
                Text(
                    Copy.attributed(
                        beat == .sheet
                            ? Copy.c013
                            : Copy.c014
                    )
                )
                .typeStyle(Tokens.TypeScale.body, weight: Tokens.TypeScale.Weight.regular, color: Tokens.Palette.textMuted)
                .padding(.horizontal, Tokens.Chrome.gutter)
                .padding(.top, Layout.plan_sheet.top(inside: 0))
                Spacer(minLength: 0)
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .planetBorn:
            VStack(alignment: .trailing, spacing: 0) {
                Spacer(minLength: 0)
                Text(Copy.c016)
                    .typeStyle(Tokens.TypeScale.statement, weight: Tokens.TypeScale.Weight.regular)
                Spacer(minLength: 0)
            }
            .padding(.horizontal, Tokens.Chrome.gutter)
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .trailing)

        case .arcScored:
            // The throw is over, so the way on is `continue` — the same capsule, in the same place, that
            // S1, S2 and S3c carry (founder, 6 Dec; D-227).
            Placed(
                element: Layout.continueButton,
                baseline: Tokens.TypeScale.buttonLabel.firstBaseline,
                canvasWidth: canvas.width
            ) { alignment in continueAffordance.multilineTextAlignment(alignment) }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .arc, .arcWide:
            // The dub sits on the bottom, **centred**, exactly where S3b leaves it — one rule for the
            // dub's place in the hand, whichever screen is showing it (founder, 6 Dec; D-202). C-017 is
            // the line above it, right-aligned, so the words point at the thing they are about.
            // On S7b it also **turns**, so its long axis points up the arc toward the middle-right
            // (founder, 6 Dec; D-209). Rotating the element turns the `W` with it.
            ZStack(alignment: .bottom) {
                Diamond()
                    .rotationEffect(.degrees(beat == .arc ? 0 : Tokens.Dub.tilt))
                    .padding(.bottom, Tokens.Chrome.topAir)
                Text(Copy.c017)
                    .typeStyle(Tokens.TypeScale.body, weight: Tokens.TypeScale.Weight.regular)
                    .multilineTextAlignment(.trailing)
                    .padding(.trailing, Tokens.Chrome.gutter)
                    .padding(.bottom, Tokens.Chrome.topAir + Tokens.Dub.height + 14)
                    .frame(maxWidth: .infinity, alignment: .trailing)
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .bottom)

        case .close:
            Text(Copy.c020)
                .typeStyle(Tokens.TypeScale.statement, weight: Tokens.TypeScale.Weight.regular)
                .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .center)

        case .open:
            EmptyView()
        }
    }

    private var continueAffordance: some View {
        HStack(spacing: 8) {
            Text(Copy.c005)
                .typeStyle(
                    Tokens.TypeScale.buttonLabel,
                    weight: Tokens.TypeScale.Weight.regular,
                    color: Tokens.Palette.accentMuted
                )
            Image(systemName: "arrow.right")
                .font(.system(size: Tokens.TypeScale.buttonLabel.size, weight: .regular))
                .foregroundStyle(Tokens.Palette.accentMuted)
        }
        .padding(.horizontal, Tokens.Chrome.buttonPadX)
        .frame(height: Tokens.Chrome.buttonHeight)
        .background(
            Capsule().strokeBorder(Tokens.Palette.accentMuted, lineWidth: Tokens.Chrome.buttonStroke)
        )
    }

    // MARK: - the plan sheet, and the hold arc

    /// S5: a blue region that covers most of the screen, its top edge a minimal angled arc like a
    /// horizon line, filled with the seven fields the description names.
    private var sheet: some View {
        // The blue surface runs from the screen's top edge down to its **base**, and that base is
        // the curved edge — so it reads as the underside of a sphere rather than its horizon. The
        // base is `plan.sheet` in the manifest and the height is `chrome.sheet.height` (D-151);
        // the fields inside are still the stack they were.
        ZStack(alignment: .top) {
            // The glow first: the same silhouette, blurred, behind the surface — so the light rims the
            // **curve** where it meets the sky rather than ringing the whole panel (D-155). It was 18 pt
            // at 0.45 and measured as a 15 pt halo, which reads as an outline rather than as light, so
            // it is 40 at 0.30: four times the spread at two-thirds the weight (founder, 6 Dec; D-196).
            UndersideShape()
                .fill(sheetNear.opacity(0.30))
                .frame(height: Tokens.Chrome.sheetHeight)
                .blur(radius: Tokens.Chrome.sheetGlow)
            // The surface itself: the far end darker, the near end lighter, so a flat panel reads as
            // something curving away from the eye. One gradient, named once — the first swatch paints
            // itself with this very value so it cannot drift from the page (D-197).
            UndersideShape()
                .fill(sheetFill)
                .frame(height: Tokens.Chrome.sheetHeight)
                .overlay(alignment: .bottom) {
                    // The box and the form share a bottom edge, so the box is `8 × cell` by
                    // `12 × cell` and the form is `6 × chrome.field.height` — two expressions that are
                    // equal only while a section is two cells, which is the relationship D-177 records.
                    ZStack(alignment: .bottom) {
                        // The box is a **panel**, not an outline: a fill a touch lighter than the sheet
                        // it sits on, running from its far end to its near end so the surface is smooth
                        // rather than flat, with the hairline kept as its edge (founder, 6 Dec; D-203).
                        RoundedRectangle(cornerRadius: Tokens.Chrome.fieldBoxRadius, style: .continuous)
                            .fill(boxFill)
                            .overlay {
                                RoundedRectangle(
                                    cornerRadius: Tokens.Chrome.fieldBoxRadius,
                                    style: .continuous
                                )
                                .strokeBorder(Tokens.Palette.sheetInk, lineWidth: Tokens.Chrome.separatorWidth)
                            }
                            .frame(
                                width: 8 * Tokens.Grid.cell,
                                // the box wraps the form, so its height is the form's: five sections
                                // and the picker's taller one
                                height: boxHeight
                            )
                        sheetForm
                    }
                    .padding(.bottom, Tokens.Chrome.sheetBlockBottom)
                }
                .overlay(alignment: .top) {
                    if beat == .sheetSkipped {
                        Text(Copy.c015)
                            .typeStyle(
                                Tokens.TypeScale.counter,
                                weight: Tokens.TypeScale.Weight.semibold,
                                color: Tokens.Palette.base.opacity(0.85)
                            )
                            .padding(.top, canvas.height * 0.16)
                    }
                }
        }
        .frame(maxHeight: .infinity, alignment: .top)
        .ignoresSafeArea()
    }

    /// The sheet's form, bottom up: the Title input in large type, a Description above it, the date
    /// row (Day beside time), then the two options (repeat beside gate) — hairline-separated, centred
    /// on the screen's middle, standing off the sheet's curve. Rows are `chrome.field.height`, which
    /// is the minimum touch target and the sections butt together, so a divider is always on a 40 pt line
    /// (D-156, D-168).
    private var sheetForm: some View {
        // Five sections of `chrome.field.height` — two cells each — so **every divider falls on a 40 pt
        // line**, and each section's content is centred between the two lines that bound it. Bottom
        // up: Title, Description, the date pair, repeat, gate (founder, 6 Dec; D-168).
        // S5b shows the sheet **filled in** — the Title reads `study` and the Description `math`, in the
        // black of typed ink rather than the grey of a prompt — and the picker's red is chosen, so the
        // panel being demonstrated is the one the next screen's planet is born from (founder, 6 Dec;
        // D-203). Everything else on both beats is the same screen.
        VStack(spacing: 0) {
            section(colourPicker, height: Tokens.Chrome.fieldPickerHeight)
            section(row(Copy.c066))
            section(row(Copy.c024))
            section(datePair)
            section(row(beat == .sheetSkipped ? Copy.c072 : Copy.c022, typed: beat == .sheetSkipped))
            section(
                row(beat == .sheetSkipped ? Copy.c071 : Copy.c021, large: true, typed: beat == .sheetSkipped),
                dividerBelow: false
            )
        }
        .frame(maxWidth: .infinity)
    }

    /// A section: its content centred in `chrome.field.height`, with the hairline that closes it drawn
    /// *inside* the section — one line per boundary, and the grid stays exact because the line costs no
    /// height. Sections butt together: the form is a stack of them with no gap of its own.
    private func section<Content: View>(
        _ content: Content,
        height: CGFloat? = nil,
        dividerBelow: Bool = true
    ) -> some View {
        content
            .frame(height: height ?? Tokens.Chrome.fieldHeight)
            .frame(maxWidth: .infinity)
            .overlay(alignment: .bottom) {
                if dividerBelow {
                    Rectangle()
                        .fill(Tokens.Palette.sheetInk)
                        .frame(height: Tokens.Chrome.separatorWidth)
                        .padding(.leading, Tokens.Grid.cell)
                        .padding(.trailing, Layout.width - 9 * Tokens.Grid.cell)
                }
            }
    }

    /// The colour picker: **eleven swatches**, five on the top row and six staggered below, at
    /// `chrome.swatch.size` 28, `swatch.gap` 16 and `swatch.rowGap` 8, with `Color:` taking
    /// `swatch.labelWidth` 68 at the left (D-180…D-190; eleven since D-183). The numbers live in the
    /// tokens, not here.
    ///
    /// The numbers are solved rather than chosen: the label's 70 plus one gap of 12 plus 5 × 32 plus
    /// 4 × 12 is the 290 pt rail exactly; 32 + 12 + 32 is 76 inside 100, leaving 12 above and below.
    /// One value, no exceptions.
    private var colourPicker: some View {
        // The rows are centred on y = 18.25 already, so "closer to it by the same amount" is a
        // tighter row gap: 8 rather than the 16 between swatches (founder, 6 Dec; D-190).
        // `alignment: .leading` is load-bearing: without it a `VStack` centres each row, so the
        // shorter bottom row floats 12 pt right of the stagger the manifest describes. The sheet
        // could not show that, and the first render did not either — the verifier did (D-193).
        VStack(alignment: .leading, spacing: Tokens.Chrome.swatchRowGap) {
            // Both rows are pinned to the swatch's height. Without this the label's taller line box
            // stretches the first row and `Color.clear` — which is flexible in *both* axes — lets the
            // second stretch to fill the section, so the rows drift apart and the top one rides up
            // against the box's border. The sheet cannot show either fault; the render did (D-191).
            HStack(spacing: Tokens.Chrome.swatchGap) {
                Text(Copy.c069)
                    .typeStyle(Tokens.TypeScale.statement, color: Tokens.Palette.sheetInk)
                    .frame(width: Tokens.Chrome.swatchLabelWidth, alignment: .leading)
                swatchRow(0..<5, row: 0)
            }
            .frame(height: Tokens.Chrome.swatchSize)
            HStack(spacing: Tokens.Chrome.swatchGap) {
                // one and a half pitches left: the eleventh swatch is added on this row's own left,
                // so the row still sits in the gaps above and picks up exactly one pitch (D-183)
                Color.clear
                    .frame(
                        width: Tokens.Chrome.swatchLabelWidth - 3 * swatchHalfPitch,
                        height: Tokens.Chrome.swatchSize
                    )
                swatchRow(5..<11, row: 1)
            }
            .frame(height: Tokens.Chrome.swatchSize)
        }
        .padding(.horizontal, Tokens.Chrome.fieldInset)
    }

    /// Five swatches at their own size, spaced by the one gap — no equal cells, so the gap is the gap
    /// rather than whatever is left over (D-180).
    private func swatchRow(_ range: Range<Int>, row: Int) -> some View {
        HStack(spacing: Tokens.Chrome.swatchGap) {
            ForEach(Array(swatches[range].enumerated()), id: \.offset) { entry in
                swatch(index: range.lowerBound + entry.offset, colour: entry.element, row: row)
                    // The selection is the sheet's own blue, so the ring is what says it is chosen —
                    // a hairline in the dividers' style, `chrome.swatch.ring` wider than the swatch
                    // (founder, 6 Dec; D-188). Keyed on the absolute index, not the row's, or the
                    // second row's first swatch would wear it too.
                    .overlay {
                        if range.lowerBound + entry.offset == selectedSwatch {
                            Circle()
                                .strokeBorder(
                                    Tokens.Palette.sheetInk,
                                    lineWidth: Tokens.Chrome.separatorWidth
                                )
                                .frame(
                                    width: Tokens.Chrome.swatchSize + Tokens.Chrome.swatchRing,
                                    height: Tokens.Chrome.swatchSize + Tokens.Chrome.swatchRing
                                )
                        }
                    }
            }
        }
    }

    /// One swatch. Everything but the first is a plain disc of its own colour; the first is **the page's
    /// own colour**, which cannot be a flat hex — a disc 120 pt down a gradient is not any single value
    /// of it — so it is painted with the sheet's own gradient, in the sheet's own coordinates, and
    /// clipped to the disc.
    ///
    /// Every disc then wears a hairline edge, one of them wearing it too: **without an edge, the first
    /// swatch is indistinguishable from a hole**, and *that* is why it read as unset (D-194's question,
    /// answered D-197). The edge is what makes eleven chips read as eleven chips; the wider ring still
    /// says which is chosen. `scripts/verify.py` samples the disc against the surface beside it, so a
    @ViewBuilder
    private func swatch(index: Int, colour: Color, row: Int) -> some View {
        ZStack {
            if index == 0 {
                // The first swatch is the **app's own pale blue**, painted flat (founder, 6 Dec;
                // D-210). It used to be the panel's gradient clipped to the disc, so that in blue it was
                // literally the surface showing through — but on S5b, where the whole sheet turns red, a
                // swatch painted "the surface's colour" turned red too, and the picker lost the one
                // colourway that is always in it.
                Circle().fill(Tokens.Palette.sheet)
            } else {
                Circle().fill(colour)
            }
        }
        .frame(width: Tokens.Chrome.swatchSize, height: Tokens.Chrome.swatchSize)
        .clipShape(Circle())
        .overlay {
            Circle().strokeBorder(Tokens.Palette.sheetInk, lineWidth: Tokens.Chrome.separatorWidth)
        }
    }

    /// The selected swatch. On S5 it is the first — the sheet's own blue (D-188). On S5b it is the
    /// **red**, because the screen is demonstrating a plan being made and the next beat's planet is born
    /// from that colour (founder, 6 Dec; D-203). The red is swatch 9, the warmest of the eleven.
    private var selectedSwatch: Int { beat == .sheetSkipped ? 8 : 0 }

    /// **The plan's colour** — the one orange the plan, the surface it is made on and the planet born from
    /// it all take (founder, 6 Dec; D-213). It is the sheet's own near-end colour rather than the swatch's
    /// hex, because the screen is a picture of *one* colour arriving in the System, and the arc that
    /// connects the two has to be drawn in the colours the System actually uses.
    private var planColour: Color { Tokens.Palette.sheetPlan }

    /// The form's box, as a height and a fill. The box and the form share a bottom edge, so the box's
    /// height is the form's: the picker's taller section and five full ones (D-177).
    private var boxHeight: CGFloat {
        5 * Tokens.Chrome.fieldHeight + Tokens.Chrome.fieldPickerHeight
    }

    /// The box's fill — a touch lighter than the sheet beneath it, from its far end to its near end, so
    /// the panel reads as something laid **on** the surface rather than as a line drawn on it (D-203).
    private var boxFill: LinearGradient {
        LinearGradient(
            colors: planIsColoured
                ? [Tokens.Palette.sheetBoxPlanDeep, Tokens.Palette.sheetBoxPlan]
                : [Tokens.Palette.sheetBoxDeep, Tokens.Palette.sheetBox],
            startPoint: .top,
            endPoint: .bottom
        )
    }

    /// **The sheet takes the plan's colour** (founder, 6 Dec; D-205). On S5 it is the app's own pale blue;
    /// on S5b — where a plan is being made in red — the surface, its glow and the box inside it are all
    /// carried into that colour, so the thing being made and the surface making it are one thing.
    private var planIsColoured: Bool { beat == .sheetSkipped }

    /// The surface's near end: the app's blue, or the red when a red plan is being made.
    private var sheetNear: Color {
        planIsColoured ? Tokens.Palette.sheetPlan : Tokens.Palette.sheet
    }

    private var sheetFar: Color {
        planIsColoured ? Tokens.Palette.sheetPlanDeep : Tokens.Palette.sheetDeep
    }

    /// The sheet's fill, from the far end at the top edge to the near end at the base — the page's own
    /// colour, and the source of the first swatch's paint (D-155, D-197).
    private var sheetFill: LinearGradient {
        LinearGradient(colors: [sheetFar, sheetNear], startPoint: .top, endPoint: .bottom)
    }

    /// Half the distance between one swatch's centre and the next — the stagger's own step.
    private var swatchHalfPitch: CGFloat {
        (Tokens.Chrome.swatchSize + Tokens.Chrome.swatchGap) / 2
    }

    /// The picker's eleven colours, in order, from the palette.
    private var swatches: [Color] {
        [
            // The page's own colour, then the cool run; the bottom row reverses into the warm end,
            // so the two rows read as one sweep from the surface outward and back (D-189). The first
            // is only nominal here: `swatch` paints it with the sheet's gradient, since its colour
            // *is* the surface.
            Tokens.Palette.swatch1, Tokens.Palette.swatch2, Tokens.Palette.swatch3,
            Tokens.Palette.swatch4, Tokens.Palette.swatch5, Tokens.Palette.swatch6,
            Tokens.Palette.swatch7, Tokens.Palette.swatch8, Tokens.Palette.swatch9,
            Tokens.Palette.swatch10, Tokens.Palette.swatch11,
        ]
    }

    /// `Date` and `time` share a section, each centred on its own column — x = 3 and x = 7 — with a
    /// vertical divider in the horizontal dividers' own style at the halfway line, x = 5 (D-182).
    private var datePair: some View {
        ZStack {
            Rectangle()
                .fill(Tokens.Palette.sheetInk)
                .frame(width: Tokens.Chrome.separatorWidth, height: Tokens.Chrome.fieldHeight)
                .position(x: 5 * Tokens.Grid.cell, y: Tokens.Chrome.fieldHeight / 2)
            plain(Copy.c067).position(x: Tokens.Chrome.fieldColumnLeft, y: Tokens.Chrome.fieldHeight / 2)
            plain(Copy.c068).position(x: Tokens.Chrome.fieldColumnRight, y: Tokens.Chrome.fieldHeight / 2)
        }
    }

    /// One field's run. `typed` is the difference between a **prompt** and a **value**: a prompt is the
    /// sheet's grey ink, a value is black — the same size and weight either way, so typing into the sheet
    /// does not move a single thing (D-203).
    private func row(_ label: String, large: Bool = false, typed: Bool = false) -> some View {
        Text(label)
            .padding(.horizontal, Tokens.Chrome.fieldInset)
            .typeStyle(
                large ? Tokens.TypeScale.wordmark : Tokens.TypeScale.statement,
                // 28 pt regular reads heavier than 22 pt regular, so the larger step takes the
                // lighter weight and the two match stroke for stroke (founder, 6 Dec; D-171)
                weight: large ? Tokens.TypeScale.Weight.light : Tokens.TypeScale.Weight.regular,
                color: typed ? Tokens.Palette.sheetTyped : Tokens.Palette.sheetInk
            )
            .frame(maxWidth: .infinity, alignment: .center)
    }

    /// One half of the date pair.
    private func plain(_ label: String) -> some View {
        Text(label)
            .typeStyle(Tokens.TypeScale.statement, color: Tokens.Palette.sheetInk)
            .fixedSize()
    }

    /// S7: the semicircular arc, split into `me` and `Test`, above the held diamond.
    private var arcPicker: some View {
        VStack {
            Spacer(minLength: 0)
            arcCup
                .frame(height: 2 * Tokens.Arc.radius, alignment: .top)
                // The apex is pinned (D-211): the frame is `2 × radius` tall and its top is the apex, so
                // the padding is whatever puts that top at `chrome.arcApex`. A radius change then moves
                // the ends, never the apex.
                .padding(.bottom, Tokens.Chrome.arcApex - 2 * Tokens.Arc.radius)
        }
    }

    /// The arc in question, its two ends and their labels.
    ///
    /// One shape serves both beats. With `radius` = half the span it is exactly the semicircle S7 has
    /// drawn since the first pass; with a bigger radius the same span is a shallower curve. The frame is
    /// the old circle's box either way — `span × 2 × arc.radius` — so the apex lands where it always did.
    /// One length of the arc, as a band: hard at the outer edge, blending away towards the inside.
    private func band(from: CGFloat, to: CGFloat, colour: Color) -> some View {
        ArcBand(
            radius: Tokens.Arc.radius,
            span: Tokens.Arc.span,
            from: from,
            to: to,
            thickness: Tokens.Arc.width
        )
        .fill(
            RadialGradient(
                stops: [
                    .init(color: colour.opacity(0), location: 0),
                    .init(color: colour.opacity(0.45), location: 0.45),
                    .init(color: colour, location: 1),
                ],
                center: .center,
                startRadius: Tokens.Arc.radius - Tokens.Arc.width,
                endRadius: Tokens.Arc.radius
            )
        )
    }

    /// A **falloff**: six stops on a gentle curve, so the light eases into the black instead of meeting it
    /// on a straight line (D-215, D-216). `paper.py` carries the same stops.
    private func falloff(from start: Color, to end: Color = .clear) -> [Gradient.Stop] {
        let curve: [(CGFloat, CGFloat)] = [(0, 1.0), (0.16, 0.78), (0.34, 0.56),
                                           (0.54, 0.34), (0.78, 0.14), (1, 0)]
        return curve.map { location, share in
            .init(color: share > 0 ? start.opacity(share) : end, location: location)
        }
    }

    /// Where the orange begins, in the arc frame's coordinates — the one edge that stays sharp.
    private func seamX(radius: CGFloat, span: CGFloat) -> CGFloat {
        CupArc.point(
            radius: radius,
            span: span,
            at: Tokens.Arc.sunShare,
            in: CGRect(x: 0, y: 0, width: span, height: 2 * radius)
        ).x
    }

    /// The height of the arc's own frame — the space every point inside `arcCup` is measured in.
    private var frameH: CGFloat { 2 * Tokens.Arc.radius }

    /// The orange segment's own height below the frame's top: where the light starts.
    private var segY: CGFloat { CupArc.sagitta(radius: Tokens.Arc.radius, span: Tokens.Arc.span) }

    /// The `W`'s centre, in the arc frame's coordinates — the inward shaft's target.
    private var dubCentre: CGPoint {
        CGPoint(
            x: Tokens.Arc.span / 2,
            y: Tokens.Chrome.arcApex - Tokens.Chrome.topAir - Tokens.Dub.height / 2
        )
    }

    /// The planet's centre, in the arc frame's coordinates — the outward shaft's target.
    private var planetCentre: CGPoint {
        let screen = orbitingPlanetCentre
        let left = (Layout.width - Tokens.Arc.span) / 2
        let top = Layout.height - Tokens.Chrome.arcApex
        return CGPoint(x: screen.x - left, y: screen.y - top)
    }

    private var arcCup: some View {
        // The span is its own token and does **not** follow the radius: the arc keeps the same horizontal
        // space on both beats while its radius sets how shallow it is (D-211).
        let span = Tokens.Arc.span
        let radius = Tokens.Arc.radius   // one shape, both beats: the happy medium between a
                                         // semicircle and the wide arc S7b first drew (D-211)
        let sagitta = CupArc.sagitta(radius: radius, span: span)

        return ZStack {
            if beat == .arcWide {   // S7c has none: its arc is plain blue (D-217)
                // The light has a **direction**, and two of them (D-214):
                //   inwards, a long shaft aimed at the `W` — so the light goes to the dub, never to the
                //   side of the page — and outwards, a short strong one aimed at the planet it is bound
                //   to. Both are gradients along their own axis, not blurred copies, which is what makes
                //   the direction hold all the way out.
                ArcShaft(
                    radius: radius, span: span,
                    from: Tokens.Arc.sunShare, to: 1,
                    target: dubCentre, reach: Tokens.Arc.glowReachIn,
                    inset: Tokens.Arc.width / 2
                )
                .fill(
                    LinearGradient(
                        stops: falloff(from: planColour.opacity(Tokens.Arc.glowAlphaIn)),
                        startPoint: UnitPoint(x: 0.5, y: segY / frameH),
                        endPoint: UnitPoint(x: 0.5, y: dubCentre.y / frameH)
                    )
                )
                .blur(radius: Tokens.Arc.glowOuter * 2)   // a hard-edged shaft is a polygon, not light
                // …except at the seam: the blur would smear the wall the blue meets, and that edge is
                // meant to be sharp (founder, 6 Dec; D-216).
                .clipShape(RightOf(x: seamX(radius: radius, span: span)))
                .blendMode(.plusLighter)
                ArcShaft(
                    radius: radius, span: span,
                    from: Tokens.Arc.sunShare, to: 1,
                    target: planetCentre, reach: Tokens.Arc.glowReachOut,
                    inset: -Tokens.Arc.width / 2      // outward: from the band's outer edge
                )
                .fill(
                    LinearGradient(
                        stops: falloff(from: planColour.opacity(0), to: planColour.opacity(Tokens.Arc.glowAlphaOut)),
                        startPoint: UnitPoint(x: 0.5, y: planetCentre.y / frameH),
                        endPoint: UnitPoint(x: 0.5, y: segY / frameH)
                    )
                )
                .blur(radius: Tokens.Arc.glowOuter * 2)
                .blendMode(.plusLighter)
                // The **line** is the same band every screen draws (D-227). S7b used to lay a blurred
                // stroke over its orange half as well, which made that half read thicker and softer than
                // S7's; only the shafts above are S7b's own.
            }

            // The arc is **the two things it connects**, in their own colours: three fifths of it from
            // the left end over the top in the sun's colour, the rest in the planet's (D-208).
            // It is drawn as a **band**, not a stroke (D-220): 10 pt thick, hard on its outer edge,
            // blending away on its inner one — so it reads as light off an edge rather than as a line
            // with two ends. S7b takes a quarter of the sun's saturation out of its half.
            band(from: 0, to: Tokens.Arc.sunShare, colour: chosen)
                .saturation(beat == .arcWide ? Tokens.Arc.sunSaturation : 1)
            band(from: Tokens.Arc.sunShare, to: 1, colour: planColour)

            // The two ends it joins: the user's icon at the apex, the planet at the right end.
            Avatar(colour: chosen, diameter: 26)
                .overlay(alignment: .top) {
                    Text(Copy.c018)
                        .typeStyle(Tokens.TypeScale.body, color: Tokens.Palette.textMuted)
                        .offset(y: -24)
                }
                .position(x: span / 2, y: 0)

            PlanetBody(radius: 13, colour: chosen, isSpent: false)
                .overlay(alignment: .trailing) {
                    Text(Copy.c019)
                        .typeStyle(Tokens.TypeScale.body, color: Tokens.Palette.textMuted)
                        .offset(x: 30)
                }
                .position(x: span, y: sagitta)
        }
        .frame(width: span, height: 2 * Tokens.Arc.radius, alignment: .top)
    }

}

// MARK: - parts the description invents

/// The arc as a **cup**: a circular arc of `radius` whose apex sits at the frame's top centre and whose
/// two ends are `span` apart. `from`/`to` are fractions of its sweep, so half of the arc is one shape.
///
/// One shape for both beats (D-209): with `radius` = half the span it is exactly the semicircle S7 has
/// drawn since D-208, and with a bigger radius the same span is a shallower curve whose ends rise toward
/// the apex. Built from points rather than `addArc`, because the direction flag's sense is easy to get
/// backwards and this way the curve cannot come out mirrored on a machine I cannot compile on.
struct CupArc: Shape {
    var radius: CGFloat
    var span: CGFloat
    var from: CGFloat = 0
    var to: CGFloat = 1

    func path(in rect: CGRect) -> Path {
        CupArc.arc(radius: radius, span: span, from: from, to: to, in: rect)
    }

    static func arc(
        radius: CGFloat,
        span: CGFloat,
        from: CGFloat,
        to: CGFloat,
        in rect: CGRect
    ) -> Path {
        let half = asin(min(1, (span / 2) / radius))     // half the arc's own sweep
        let start = -CGFloat.pi / 2 - half               // the left end, going clockwise over the top
        let sweep = 2 * half
        let centre = CGPoint(x: rect.midX, y: rect.minY + radius)
        var path = Path()
        let steps = 96
        for step in 0...steps {
            let t = from + (to - from) * CGFloat(step) / CGFloat(steps)
            let angle = start + sweep * t
            let point = CGPoint(
                x: centre.x + radius * cos(angle),
                y: centre.y + radius * sin(angle)
            )
            if step == 0 { path.move(to: point) } else { path.addLine(to: point) }
        }
        return path
    }

    /// One point on the arc, at `t` along its sweep — what the end markers and the seam are placed by.
    static func point(radius: CGFloat, span: CGFloat, at t: CGFloat, in rect: CGRect) -> CGPoint {
        let half = asin(min(1, (span / 2) / radius))
        let angle = -CGFloat.pi / 2 - half + 2 * half * t
        return CGPoint(
            x: rect.midX + radius * cos(angle),
            y: rect.minY + radius + radius * sin(angle)
        )
    }

    /// How far the ends sit below the apex: 150 at `radius` = 150, 63 at 210.
    static func sagitta(radius: CGFloat, span: CGFloat) -> CGFloat {
        let halfSpan = span / 2
        let squared = radius * radius - halfSpan * halfSpan
        return radius - max(0, squared).squareRoot()
    }
}

/// A **shaft of light** from a segment of the arc toward a point: the segment's own band, extruded
/// toward `target` by `reach` of the way there, so it converges on that point as it goes.
///
/// This is what replaces a blurred copy of the stroke (D-214). A blur spreads in every direction at once,
/// which is why the earlier glow reached the side of the page and the light had no direction; a shaft
/// travels the one way it is aimed and stops, and where it stops is the thing it illuminates.
struct ArcShaft: Shape {
    var radius: CGFloat
    var span: CGFloat
    var from: CGFloat
    var to: CGFloat
    /// In the same coordinate space as `rect`: the point the light is travelling toward.
    var target: CGPoint
    /// How much of the distance to the target the shaft covers.
    var reach: CGFloat
    /// How far inside the arc the shaft starts: the band's own half-width, so the orange band is not
    /// swallowed by its own light.
    var inset: CGFloat = 0

    func path(in rect: CGRect) -> Path {
        let steps = 24
        let edge = (0...steps).map { step -> CGPoint in
            let t = from + (to - from) * CGFloat(step) / CGFloat(steps)
            let point = CupArc.point(radius: radius, span: span, at: t, in: rect)
            return CGPoint(x: point.x, y: point.y + inset)
        }
        let far = edge.reversed().map { point -> CGPoint in
            CGPoint(
                x: point.x + (target.x - point.x) * reach,
                y: point.y + (target.y - point.y) * reach
            )
        }
        var path = Path()
        path.move(to: edge[0])
        edge.dropFirst().forEach { path.addLine(to: $0) }
        far.forEach { path.addLine(to: $0) }
        path.closeSubpath()
        return path
    }
}

/// The arc as a **band**: a thin sweep whose outer edge is the arc and whose inner edge is `thickness`
/// inside it. Filled with a radial gradient it has a hard outside edge and a soft inner one — the light
/// side is where the arc faces the thing it is aimed at (D-220).
struct ArcBand: Shape {
    var radius: CGFloat        // the outer edge
    var span: CGFloat
    var from: CGFloat
    var to: CGFloat
    var thickness: CGFloat

    func path(in rect: CGRect) -> Path {
        let steps = 60
        let outer = (0...steps).map { step -> CGPoint in
            let t = from + (to - from) * CGFloat(step) / CGFloat(steps)
            return CupArc.point(radius: radius, span: span, at: t, in: rect)
        }
        let inner = outer.reversed().map { point -> CGPoint in
            // the same angle, `thickness` further in
            let dx = point.x - rect.midX, dy = point.y - (rect.minY + radius)
            let length = max(0.0001, (dx * dx + dy * dy).squareRoot())
            let k = (length - thickness) / length
            return CGPoint(x: rect.midX + dx * k, y: rect.minY + radius + dy * k)
        }
        var path = Path()
        path.move(to: outer[0])
        outer.dropFirst().forEach { path.addLine(to: $0) }
        inner.forEach { path.addLine(to: $0) }
        path.closeSubpath()
        return path
    }
}

/// **A raindrop**: a round belly with a point at the top, as wide as `Drop.aspect` of its length.
struct Raindrop: Shape {
    func path(in rect: CGRect) -> Path {
        let radius = rect.width / 2
        let belly = CGPoint(x: rect.midX, y: rect.maxY - radius)
        let tip = CGPoint(x: rect.midX, y: rect.minY)
        let left = CGPoint(x: rect.minX, y: belly.y)
        let right = CGPoint(x: rect.maxX, y: belly.y)
        let shoulder = (belly.y - tip.y) * 0.55

        var path = Path()
        path.move(to: tip)
        // the two sides leave the tip and arrive **tangent to the belly**, so the silhouette is smooth
        // everywhere except the point — which is the whole of what makes a drop a drop (D-219)
        path.addCurve(
            to: left,
            control1: CGPoint(x: rect.midX - radius * 0.30, y: tip.y + (belly.y - tip.y) * 0.30),
            control2: CGPoint(x: rect.minX, y: tip.y + shoulder)
        )
        path.addArc(
            center: belly,
            radius: radius,
            startAngle: .degrees(180),
            endAngle: .degrees(0),
            clockwise: true
        )
        path.addCurve(
            to: tip,
            control1: CGPoint(x: rect.maxX, y: tip.y + shoulder),
            control2: CGPoint(x: rect.midX + radius * 0.30, y: tip.y + (belly.y - tip.y) * 0.30)
        )
        path.closeSubpath()
        return path
    }
}

/// Everything to the right of a vertical line — a **hard wall**, used to keep an edge crisp beneath a blur.
struct RightOf: Shape {
    var x: CGFloat

    func path(in rect: CGRect) -> Path {
        Path(CGRect(x: x, y: -rect.height * 4, width: rect.width * 8, height: rect.height * 9))
    }
}

struct UndersideShape: Shape {
    /// A "very light / baby blue" surface with **one curved edge, at its base** — the founder's
    /// correction of 6 Dec: the arc reads as the underside of a sphere, not a horizon at the top
    /// (D-151). The same minimal arc as before, mirrored.
    ///
    /// `nonisolated` because `Shape` is not a main-actor protocol: under `-default-isolation=MainActor`
    /// (D-116) a plain conformance crosses isolation boundaries, which Swift 6 errors on from Xcode 27
    /// (D-146). A path is pure geometry and needs no actor.
    nonisolated func path(in rect: CGRect) -> Path {
        var path = Path()
        let rise = rect.width * 0.09
        path.move(to: CGPoint(x: 0, y: 0))
        path.addLine(to: CGPoint(x: rect.width, y: 0))
        path.addLine(to: CGPoint(x: rect.width, y: rect.height - rise))
        path.addQuadCurve(
            to: CGPoint(x: 0, y: rect.height),
            control: CGPoint(x: rect.width * 0.5, y: rect.height + rise * 0.15)
        )
        path.closeSubpath()
        return path
    }
}

/// The user's avatar: "a relatively dark base colour, with brightly coloured streaks going in and
/// out of the circle and little pops of colour" (DESCRIPTION Part 1, S2). Icon design is deferred;
/// this is the intent, drawn at the only size we have.
struct Avatar: View {
    let colour: Color
    var diameter: CGFloat = 56

    var body: some View {
        ZStack {
            Circle()
                .fill(
                    RadialGradient(
                        gradient: Gradient(colors: [colour.opacity(0.85), colour.opacity(0.35)]),
                        center: UnitPoint(x: 0.35, y: 0.3),
                        startRadius: 1,
                        endRadius: diameter * 0.5
                    )
                )
            Circle()
                .trim(from: 0.08, to: 0.32)
                .stroke(Tokens.Palette.text.opacity(0.5), style: StrokeStyle(lineWidth: 1.5, lineCap: .round))
                .padding(diameter * 0.16)
                .rotationEffect(.degrees(24))
            Circle()
                .trim(from: 0.55, to: 0.82)
                .stroke(Tokens.Palette.text.opacity(0.28), style: StrokeStyle(lineWidth: 1.5, lineCap: .round))
                .padding(diameter * 0.10)
                .rotationEffect(.degrees(-38))
            Circle()
                .fill(Tokens.Palette.text.opacity(0.75))
                .frame(width: diameter * 0.09, height: diameter * 0.09)
                .offset(x: diameter * 0.22, y: -diameter * 0.18)
            Circle()
                .fill(Tokens.Palette.accent.opacity(0.8))
                .frame(width: diameter * 0.06, height: diameter * 0.06)
                .offset(x: -diameter * 0.24, y: diameter * 0.20)
        }
        .frame(width: diameter, height: diameter)
    }
}

/// "A diamond with a `W` on it" (DESCRIPTION Part 1, S3) — the dub itself.
/// The dub, as it appears in the hand and in flight: a **wide** lozenge, `dub.width` × `dub.height`
/// (168 × 120 since D-214), with the
/// `W` upright inside it. Not a rotated square — a square turned 45° is always as tall as it is
/// wide, and the founder's dub is wider than it is tall (D-120).
struct Diamond: View {
    var width: CGFloat = Tokens.Dub.width
    var height: CGFloat = Tokens.Dub.height

    var body: some View {
        Lozenge(rounding: Tokens.Dub.rounding, shoulder: Tokens.Dub.shoulder)
            .fill(
                LinearGradient(
                    colors: [Tokens.Palette.text, Tokens.Palette.textMuted],
                    startPoint: .topLeading,
                    endPoint: .bottomTrailing
                )
            )
            .frame(width: width, height: height)
            .overlay {
                Text("W")
                    .font(.system(size: height * 0.34, weight: .semibold))
                    .foregroundStyle(Tokens.Palette.base)
            }
    }
}

/// A rhombus with rounded corners, sized to whatever frame it is given — so `dub.width` × `dub.height` is a
/// lozenge and 58 × 58 would be the old rotated square. The corners are cut back by `rounding`
/// along each edge and joined with a quad curve through the vertex.
/// **The dub** — a diamond with very curved corners, its widest line a little below the middle, so the
/// top half is longer than the bottom and the whole shape is a faint, abstracted arrowhead (D-212).
/// It is wider than it is tall at `dub.width` × `dub.height` (D-120, D-212), and the `W` sits in the
/// middle of it.
struct Lozenge: Shape {
    var rounding: CGFloat = 0.22
    /// Where the shape is widest, as a fraction of its height from the top. 0.5 is the symmetric diamond;
    /// 0.58 gives the arrowhead its longer top.
    var shoulder: CGFloat = 0.5

    /// `nonisolated` because `Shape` is not a main-actor protocol: under `-default-isolation=MainActor`
    /// (D-116) a plain conformance crosses isolation boundaries, which Swift 6 errors on from Xcode 27
    /// (D-146). A path is pure geometry and needs no actor.
    nonisolated func path(in rect: CGRect) -> Path {
        let waist = rect.minY + rect.height * shoulder
        let points = [
            CGPoint(x: rect.midX, y: rect.minY),
            CGPoint(x: rect.maxX, y: waist),
            CGPoint(x: rect.midX, y: rect.maxY),
            CGPoint(x: rect.minX, y: waist),
        ]
        let cut = min(rect.width, rect.height) * rounding
        var path = Path()

        for index in 0..<4 {
            let previous = points[(index + 3) % 4]
            let corner = points[index]
            let next = points[(index + 1) % 4]

            let incoming = shortened(corner, toward: previous, by: cut)
            let outgoing = shortened(corner, toward: next, by: cut)

            if index == 0 { path.move(to: incoming) } else { path.addLine(to: incoming) }
            path.addQuadCurve(to: outgoing, control: corner)
        }

        path.closeSubpath()

        // Rounded corners pull the extremes inward — a quad curve reaching a corner only gets
        // three quarters of the way there — so the shape is normalised onto its own bounding box.
        // Without this a 200 × 120 frame draws 177 × 106, which is measurably not what was asked
        // for (D-120).
        let box = path.boundingRect
        guard box.width > 0, box.height > 0 else { return path }
        let normalise = CGAffineTransform(translationX: -box.minX, y: -box.minY)
            .concatenating(
                CGAffineTransform(
                    scaleX: rect.width / box.width,
                    y: rect.height / box.height
                )
            )
        return path.applying(normalise)
    }

    private func shortened(_ point: CGPoint, toward target: CGPoint, by distance: CGFloat) -> CGPoint {
        let dx = target.x - point.x, dy = target.y - point.y
        let length = max(0.001, CGFloat((Double(dx * dx + dy * dy)).squareRoot()))
        return CGPoint(x: point.x + dx / length * distance, y: point.y + dy / length * distance)
    }
}
